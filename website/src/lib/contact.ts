export interface ContactMessage {
  reason: string;
  subject: string;
  name: string;
  email: string;
  message: string;
  details: Record<string, string>;
}

/**
 * Hook for the contact form. NOT CONNECTED YET: this resolves without sending anything, and the
 * page says so. Once a backend exists, POST the message here and return { sent: true }; the
 * "nothing was sent" notice then goes away by itself. Throw if sending fails.
 */
export async function sendContact(_m: ContactMessage): Promise<{ sent: boolean }> {
  return { sent: false };
}
