import { siApple, siFirefoxbrowser, siGooglechrome, siSafari } from 'simple-icons';

export type AppIconId = 'mac' | 'windows' | 'chrome' | 'firefox' | 'safari';
const PATHS: Record<AppIconId, string> = {
  mac: siApple.path, chrome: siGooglechrome.path, firefox: siFirefoxbrowser.path, safari: siSafari.path,
  windows: 'M2 2h9.5v9.5H2zM12.5 2H22v9.5h-9.5zM2 12.5h9.5V22H2zM12.5 12.5H22V22h-9.5z',
};

// Systems and browsers, in the surrounding text colour. Decorative: the name is always next to it.
export default function AppIcon({ id }: { id: AppIconId }) {
  return <svg className="aicon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d={PATHS[id]} /></svg>;
}
