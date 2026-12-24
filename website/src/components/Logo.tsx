// The study-ops mark: an open book whose pages lean like code brackets. public/favicon.svg and the
// PNG icons are the same drawing, so change them together.
export default function Logo() {
  return (
    <svg className="mark" viewBox="0 0 32 32" aria-hidden="true">
      <defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#7a68ff" /><stop offset=".6" stopColor="#5558ea" /><stop offset="1" stopColor="#22b4cd" /></linearGradient></defs>
      <rect width="32" height="32" rx="8" fill="url(#lg)" />
      <path d="M15 11 6 7.5v14L15 25z" fill="#fff" /><path d="m17 11 9-3.5v14L17 25z" fill="#fff" opacity=".68" />
    </svg>
  );
}
