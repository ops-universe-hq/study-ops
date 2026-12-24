// Two code cards drawn in SVG. The outer groups hold each card's resting angle; the inner
// groups carry the motion (fade in, float, code lines writing themselves) in CSS.
export default function CodeCards() {
  return (
    <div className="code-cards" aria-hidden="true">
      <svg className="tilt" viewBox="0 0 560 420">
        <defs>
          <linearGradient id="ha" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="var(--primary)" /><stop offset="1" stopColor="var(--accent)" /></linearGradient>
        </defs>
        <circle className="orb o1" cx="330" cy="220" r="190" fill="url(#ha)" opacity=".10" />
        <circle className="orb o2" cx="330" cy="220" r="128" fill="url(#ha)" opacity=".12" />
        <g transform="rotate(-8 330 220)">
          <g className="hcard c1">
            <rect className="face" x="200" y="90" width="230" height="150" rx="22" fill="var(--surface)" stroke="var(--line-strong)" strokeWidth="2" />
            <rect x="222" y="112" width="64" height="18" rx="9" fill="var(--hard-bg)" />
            <rect className="ln" x="222" y="146" width="180" height="12" rx="6" fill="var(--ink)" opacity=".85" />
            <rect className="ln" x="222" y="168" width="140" height="10" rx="5" fill="var(--mute)" opacity=".5" />
            <rect className="ln" x="222" y="190" width="160" height="10" rx="5" fill="var(--mute)" opacity=".5" />
            <circle className="dot" cx="400" cy="121" r="11" fill="url(#ha)" />
          </g>
        </g>
        <g transform="rotate(6 330 220)">
          <g className="hcard c2">
            <rect className="face" x="270" y="210" width="230" height="150" rx="22" fill="var(--code-bg)" stroke="var(--line-strong)" strokeWidth="2" />
            <rect className="ln" x="292" y="236" width="58" height="11" rx="5.5" fill="var(--primary)" />
            <rect className="ln" x="360" y="236" width="88" height="11" rx="5.5" fill="var(--accent)" />
            <rect className="ln" x="310" y="260" width="140" height="11" rx="5.5" fill="#9be3b8" opacity=".8" />
            <rect className="ln" x="310" y="284" width="110" height="11" rx="5.5" fill="#fcd34d" opacity=".8" />
            <rect className="ln" x="292" y="308" width="80" height="11" rx="5.5" fill="var(--accent)" opacity=".7" />
          </g>
        </g>
        <g className="glyph g1"><path d="M120 120 l-36 36 36 36" stroke="var(--primary)" strokeWidth="14" fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>
        <g className="glyph g2"><path d="M150 300 l40-90" stroke="var(--accent)" strokeWidth="14" strokeLinecap="round" /></g>
      </svg>
    </div>
  );
}
