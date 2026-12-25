import { load, save, type Auth } from '../storage.ts';
import { GitHubError, github } from './api.ts';

const DEVICE_CODE = 'https://github.com/login/device/code';
const ACCESS_TOKEN = 'https://github.com/login/oauth/access_token';

export interface DeviceCode { device_code: string; user_code: string; verification_uri: string; expires_in: number; interval: number }
interface TokenReply {
  access_token?: string; refresh_token?: string; expires_in?: number;
  error?: string; error_description?: string; interval?: number;
}

async function post<T>(url: string, fields: Record<string, string>): Promise<T> {
  const response = await fetch(url, { method: 'POST', headers: { accept: 'application/json' }, body: new URLSearchParams(fields) });
  if (!response.ok) throw new GitHubError(response.status, `GitHub sign-in returned ${response.status}`);
  return (await response.json()) as T;
}

const login = async (token: string) => (await github<{ login: string }>(token, 'GET', '/user')).login;

const appAuth = (reply: TokenReply, name: string): Auth => ({
  kind: 'app',
  login: name,
  token: reply.access_token!,
  ...(reply.expires_in && { expiresAt: Date.now() + reply.expires_in * 1000 }),
  ...(reply.refresh_token && { refreshToken: reply.refresh_token }),
});

/** Signs in with a personal access token, after checking that GitHub accepts it. */
export async function connectWithToken(token: string): Promise<Auth> {
  const auth: Auth = { kind: 'token', token, login: await login(token) };
  await save('auth', auth);
  return auth;
}

export async function startDeviceFlow(clientId: string): Promise<DeviceCode> {
  const reply = await post<DeviceCode & TokenReply>(DEVICE_CODE, { client_id: clientId });
  if (reply.error) throw new Error(reply.error_description ?? reply.error);
  return reply;
}

/** Waits for the user to approve the code on github.com, then signs in. Rejects at once when the signal is aborted. */
export async function finishDeviceFlow(clientId: string, device: DeviceCode, signal?: AbortSignal): Promise<Auth> {
  let interval = device.interval;
  const deadline = Date.now() + device.expires_in * 1000;
  while (Date.now() < deadline) {
    await new Promise<void>((resolve, reject) => {
      signal?.throwIfAborted();
      signal?.addEventListener('abort', () => reject(signal.reason), { once: true });
      setTimeout(resolve, interval * 1000);
    });
    const reply = await post<TokenReply>(ACCESS_TOKEN, {
      client_id: clientId,
      device_code: device.device_code,
      grant_type: 'urn:ietf:params:oauth:grant-type:device_code',
    });
    if (reply.access_token) {
      const auth = appAuth(reply, await login(reply.access_token));
      signal?.throwIfAborted();
      await save('auth', auth);
      return auth;
    }
    if (reply.error === 'slow_down') interval = reply.interval ?? interval + 5;
    else if (reply.error === 'access_denied') throw new Error('The request was cancelled on GitHub');
    else if (reply.error === 'expired_token') break;
    else if (reply.error !== 'authorization_pending') throw new Error(reply.error_description ?? reply.error ?? 'GitHub sign-in failed');
  }
  throw new Error('The code expired. Start again to get a new one.');
}

/** A token that is valid now, or null when signed out. App tokens last 8 hours and are renewed here. */
export function currentToken(clientId: string): Promise<string | null> {
  // A refresh token works once, so the settings page and the background must not renew at the same time.
  return navigator.locks.request('study-ops-auth', async () => {
    const auth = await load('auth');
    if (!auth) return null;
    if (auth.kind === 'token' || !auth.expiresAt || auth.expiresAt - Date.now() > 5 * 60_000) return auth.token;
    if (!auth.refreshToken) throw new GitHubError(401, 'GitHub sign-in expired');
    const reply = await post<TokenReply>(ACCESS_TOKEN, { client_id: clientId, grant_type: 'refresh_token', refresh_token: auth.refreshToken });
    if (!reply.access_token) throw new GitHubError(401, 'GitHub sign-in expired');
    const renewed = appAuth(reply, auth.login);
    await save('auth', renewed);
    return renewed.token;
  });
}
