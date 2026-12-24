import type { PlatformId } from '../data/types';
import { PATHS } from './PlatformIcon';

// Original artwork: a developer at their desk, working through a problem on the screen beside them.
// The drawing at rest is the finished frame (code written, tests green, "Accepted" showing, smiling);
// CSS adds all the motion, so reduced motion simply gets the still picture.
const V = '#9d8cff', C = '#3fd8e8', G = '#7ee2a8', Y = '#fcd34d', W = '#c9cef0';
const HAIR = '#5f3a22', INK = '#2a1f45', SKIN = '#f2bd9b', SKIN_SHADE = '#d9906f';
const CODE: [x: number, w: number, fill: string][][] = [
  [[0, 34, V], [40, 74, C]],
  [[14, 52, W], [72, 40, Y]],
  [[14, 28, V], [48, 96, W]],
  [[28, 84, G], [118, 34, Y]],
  [[28, 60, C], [94, 46, W]],
  [[14, 40, V], [60, 58, G]],
];
const TESTS = ['✓ arrays', '✓ graphs', '✓ dp', '3 passed'];
const BADGES: { id: PlatformId; x: number; y: number }[] = [
  { id: 'leetcode', x: 104, y: 98 }, { id: 'codechef', x: 322, y: 86 }, { id: 'codeforces', x: 524, y: 118 },
  { id: 'gfg', x: 34, y: 114 }, { id: 'hackerrank', x: 282, y: 144 },
];
const at = (n: number) => ({ '--n': n }) as React.CSSProperties;

function Person() {
  return (
    <g className="dv-lean">
      <g className="dv-breath">
        {/* hood behind the neck */}
        <path d="M138 274c-2-34 24-46 54-46s56 12 54 46l-20 26h-68Z" fill="#4a44c4" />
        {/* torso */}
        <path d="M158 266c-30 8-54 16-64 44-8 30-10 66-10 106h216c0-40-2-76-10-106-10-28-34-36-64-44-12 16-56 16-68 0Z" fill="url(#dv-hoodie)" />
        <path d="M290 312c7 28 9 60 9 100" fill="none" stroke={C} strokeWidth="3" strokeLinecap="round" opacity=".75" />
        <path d="M95 308c-7 26-10 56-10 90" fill="none" stroke="#c4b8ff" strokeWidth="3" strokeLinecap="round" opacity=".55" />
        <path d="M140 368h104l10 44H130Z" fill="#4a44c4" opacity=".45" />
      </g>
      <g className="dv-nod">
        {/* neck, with the head's soft shadow */}
        <path d="M173 224h37v38c0 12-8 22-19 24-11-2-18-12-18-24Z" fill={SKIN_SHADE} />
        <path d="M173 230c10 16 28 18 37 6v-10h-37Z" fill="#b8704f" opacity=".5" />
      </g>
      <g className="dv-breath">
        {/* hood collar, drawstrings and the print on the chest */}
        <path d="M150 260c4 22 20 36 42 46-26 4-50-8-56-30-2-8 4-16 14-16Z" fill="#7d74f5" /><path d="M234 260c-4 22-20 36-42 46 26 4 50-8 56-30 2-8-4-16-14-16Z" fill="#655ce8" />
        <path d="M178 300c-2 10 0 18-3 28M206 300c2 10 0 18 4 29" fill="none" stroke="#e8e6ff" strokeWidth="3.5" strokeLinecap="round" />
        <text x="192" y="359" textAnchor="middle" fontSize="25" fontWeight="700" fontFamily="var(--mono)" fill="#f1efff">{'{ }'}</text>
      </g>

      {/* head */}
      <g className="dv-nod"><g transform="matrix(1.08 0 0 1.08 -15.4 -9)">
        {/* short sides, then the messy top and a cowlick behind the headphone band */}
        <path d="M151 190c-8-26-6-56 14-68 18-14 50-12 62 6 13 14 11 40 4 60Z" fill={HAIR} />
        <path d="M152 150c-4-28 10-46 30-49l-5-7c8 0 15 3 20 7 0-9 6-17 16-20-3 8-2 16 3 23 15 6 22 24 18 46Z" fill={HAIR} />
        <path d="M201 102c1-7 4-12 8-16M224 112c3 3 5 6 7 10" fill="none" stroke="#a8754a" strokeWidth="2" strokeLinecap="round" opacity=".8" />
        <path d="M155 172c0-24 14-34 37-34s38 12 38 38c0 32-13 62-36 63-24-1-39-30-39-67Z" fill="url(#dv-face)" />
        <path d="M229 168c3 32-8 66-31 70" fill="none" stroke={C} strokeWidth="2.5" strokeLinecap="round" opacity=".6" />
        <ellipse cx="172" cy="212" rx="8" ry="5" fill="#ee7f78" opacity=".35" /><ellipse cx="217" cy="212" rx="7" ry="5" fill="#ee7f78" opacity=".35" />
        {/* straight fringe swept from a side part */}
        <path d="M211 121c-21-6-47 1-55 19-4 10-5 22-4 38l6-14 2 7 7-16 2 9 10-13 2 10 12-13 3 8 10-14 5 7c3-10 3-20 0-28Z" fill="url(#dv-hair)" />
        <path d="M211 121c13 1 21 12 22 25 1 12 0 22-1 32l-5-14-5-12-3 7c-5-10-8-22-8-38Z" fill="url(#dv-hair)" />
        <path d="M204 128c-14-2-28 4-36 16M204 135c-9 1-17 5-23 12M218 130c6 4 9 10 10 18" fill="none" stroke="#c08a59" strokeWidth="2" strokeLinecap="round" opacity=".75" />
        <path d="M211 122c-1 6-1 12 1 18" fill="none" stroke="#40240f" strokeWidth="2" strokeLinecap="round" opacity=".7" />
        {/* face */}
        <path className="dv-brows" d="M168 178c5-4 12-4 17-1M204 177c5-3 11-3 16 1" fill="none" stroke={HAIR} strokeWidth="3.5" strokeLinecap="round" />
        <g className="dv-look"><g className="dv-eyes">
          <ellipse cx="178" cy="195" rx="4.5" ry="5.8" fill={INK} /><ellipse cx="212" cy="195" rx="4.5" ry="5.8" fill={INK} />
          <circle cx="180" cy="192.5" r="1.7" fill="#fff" /><circle cx="214" cy="192.5" r="1.7" fill="#fff" />
        </g></g>
        <path d="M196 200c3 5 3 8-2 10" fill="none" stroke="#c27a5b" strokeWidth="2.5" strokeLinecap="round" />
        <path className="dv-calm" d="M187 221c5 3 12 3 17 0" fill="none" stroke="#8f3f47" strokeWidth="2.8" strokeLinecap="round" />
        <g className="dv-smile"><path d="M181 217c8 3 20 3 28-1-2 11-8 15-15 15s-12-5-13-14Z" fill="#7d2f3f" /><path d="M184 218.5c7 2 16 2 22-.5l-1.5 4c-6 1.5-13 1.5-19 0Z" fill="#fff" /></g>
        {/* glasses, catching the screen */}
        <g fill={C} fillOpacity=".13" stroke={INK} strokeWidth="2.8"><rect x="163.5" y="184" width="28" height="23" rx="8.5" /><rect x="199" y="184" width="28" height="23" rx="8.5" /><path d="M191.5 193c2-2.5 5.5-2.5 7.5 0M163.5 192l-9-2" fill="none" /></g>
        <path className="dv-glint" d="m180 187 6 0-9 17h-5ZM216 187h5l-9 17h-4Z" fill="#c9f8ff" opacity=".45" />
        {/* over-ear headphones: black, with a glowing violet rim */}
        <g className="dv-led" fill="none" stroke="#8b6cff" opacity=".45"><path d="M149 186C140 82 244 82 236 184" strokeWidth="14" opacity=".5" /><rect x="135" y="168" width="25" height="46" rx="12.5" strokeWidth="5" opacity=".6" /><rect x="225" y="168" width="23" height="46" rx="11.5" strokeWidth="5" opacity=".6" /></g>
        <path d="M149 186C140 82 244 82 236 184" fill="none" stroke="#14121d" strokeWidth="8" strokeLinecap="round" /><path d="M147.5 160C150 90 234 90 237.5 158" fill="none" stroke="#a78bfa" strokeWidth="1.8" strokeLinecap="round" />
        <rect x="138" y="171" width="19" height="40" rx="9.5" fill="#14121d" stroke="#8b6cff" strokeWidth="1.5" /><rect x="228" y="171" width="17" height="40" rx="8.5" fill="#14121d" stroke="#8b6cff" strokeWidth="1.5" />
        <path d="M145 181v20M239 181v20" stroke="#c4b0ff" strokeWidth="3" strokeLinecap="round" />
      </g></g>

      {/* sleeves, cuffs and hands */}
      <path d="M110 324c-12 26-24 48-16 62 8 12 36 14 62 14" fill="none" stroke="url(#dv-sleeve)" strokeWidth="36" strokeLinecap="round" strokeLinejoin="round" />
      <path d="M274 324c12 26 24 48 16 62" fill="none" stroke="#5a55e0" strokeWidth="36" strokeLinecap="round" />
      <rect x="150" y="383" width="12" height="34" rx="6" fill="#4a44c4" />
      <g className="dv-hand l"><path d="M160 388c10-3 20-2 27 3 5 4 6 12 3 18h-30Z" fill={SKIN} /><path d="M172 409v-7M181 409v-7" stroke={SKIN_SHADE} strokeWidth="2" strokeLinecap="round" /></g>
      <g className="dv-arm">
        <path d="M290 386c-8 12-30 14-50 14" fill="none" stroke="#5a55e0" strokeWidth="36" strokeLinecap="round" />
        <rect x="234" y="383" width="12" height="34" rx="6" fill="#4038b4" />
        <g className="dv-hand"><path d="M236 388c-10-3-20-2-27 3-5 4-6 12-3 18h30Z" fill={SKIN} /><path d="M224 409v-7M215 409v-7" stroke={SKIN_SHADE} strokeWidth="2" strokeLinecap="round" /></g>
      </g>
      <path d="M300 352c8 16 12 30 6 42" fill="none" stroke={C} strokeWidth="3" strokeLinecap="round" opacity=".7" />
      {/* the same forearm raised, hand on chin: drawn pointing up from the elbow, only seen while thinking */}
      <g transform="translate(286 390) rotate(-27)"><g className="dv-think">
        <path d="M0 0V-124" stroke="#453fb8" strokeWidth="37" strokeLinecap="round" /><path d="M0 0V-124" stroke="#6d66f0" strokeWidth="33" strokeLinecap="round" />
        <rect x="-18" y="-141" width="36" height="13" rx="6.5" fill="#4038b4" />
        <g transform="translate(0 -146) rotate(27)">
          <path d="M5-10c6-8 5-16 2-23" fill="none" stroke={SKIN} strokeWidth="9" strokeLinecap="round" />
          <rect x="-20" y="-19" width="34" height="27" rx="12" fill={SKIN} /><path d="M-6-14h-20" stroke={SKIN} strokeWidth="9" strokeLinecap="round" />
          <path d="M-24-9h15M-17-2h9" stroke={SKIN_SHADE} strokeWidth="2" strokeLinecap="round" />
        </g>
      </g></g>
    </g>
  );
}

export default function DevScene() {
  return (
    <div className="dev-scene" aria-hidden="true">
      <svg className="tilt" viewBox="0 46 560 492">
        <defs>
          <linearGradient id="dv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="var(--primary)" /><stop offset="1" stopColor="var(--accent)" /></linearGradient>
          <linearGradient id="dv-hoodie" x1="0" y1="0" x2="1" y2=".7"><stop offset="0" stopColor="#8d82ff" /><stop offset=".6" stopColor="#6660ee" /><stop offset="1" stopColor="#4f6fe6" /></linearGradient>
          <linearGradient id="dv-sleeve" gradientUnits="userSpaceOnUse" x1="76" y1="320" x2="160" y2="410"><stop offset="0" stopColor="#9a90ff" /><stop offset="1" stopColor="#6a63f0" /></linearGradient>
          <linearGradient id="dv-face" x1="0" y1=".3" x2="1" y2=".5"><stop offset="0" stopColor="#dd9876" /><stop offset=".45" stopColor={SKIN} /><stop offset="1" stopColor="#f8d0b3" /></linearGradient>
          <linearGradient id="dv-hair" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stopColor="#6b4328" /><stop offset="1" stopColor="#956239" /></linearGradient>
          <clipPath id="dv-screen"><rect x="318" y="186" width="212" height="148" rx="7" /></clipPath>
        </defs>
        <circle className="orb" cx="280" cy="290" r="226" fill="url(#dv)" opacity=".10" />
        <circle className="orb o2" cx="280" cy="290" r="156" fill="url(#dv)" opacity=".10" />
        <ellipse cx="280" cy="527" rx="236" ry="9" fill="var(--dv-shade)" />

        {/* main monitor, turned towards the viewer */}
        <path d="M410 340h28l6 72h-40z" fill="var(--dv-metal-2)" /><rect x="380" y="404" width="88" height="9" rx="4.5" fill="var(--dv-metal)" />
        <rect x="308" y="176" width="232" height="168" rx="14" fill="var(--dv-metal)" /><rect x="318" y="186" width="212" height="148" rx="7" fill="#0d1226" />
        <g clipPath="url(#dv-screen)">
          <rect x="318" y="186" width="212" height="21" fill="#1a2140" />
          <circle cx="330" cy="196.5" r="3.5" fill="#fb7185" /><circle cx="341" cy="196.5" r="3.5" fill={Y} /><circle cx="352" cy="196.5" r="3.5" fill={G} />
          {CODE.map((line, n) => (
            <g key={n}>
              <text x="328" y={226 + n * 18} fill="#5b658f" fontSize="9" fontFamily="var(--mono)">{n + 1}</text>
              <g className="dv-line" style={at(n)}>{line.map(([x, w, fill]) => <rect key={x} x={346 + x} y={219 + n * 18} width={w} height="7.5" rx="3.7" fill={fill} />)}</g>
            </g>
          ))}
          <rect className="dv-caret" x="470" y="306" width="3" height="13" rx="1.5" fill={C} />
        </g>

        {/* second monitor: a terminal running the tests */}
        <path d="M36 330h18l4 82H32z" fill="var(--dv-metal-2)" />
        <rect x="-4" y="210" width="100" height="124" rx="11" fill="var(--dv-metal)" /><rect x="3" y="217" width="86" height="110" rx="5" fill="#0d1226" />
        <g fontSize="11" fontWeight="600" fontFamily="var(--mono)" fill={G}>
          <text x="11" y="236" fill={W}>$ run tests</text>
          {TESTS.map((t, n) => <text key={t} className="dv-out" style={at(n)} x="11" y={(n === 3 ? 262 : 256) + n * 17} fill={n === 3 ? '#34d399' : undefined}>{t}</text>)}
        </g>

        <Person />

        {/* desk and keyboard */}
        <rect x="136" y="405" width="126" height="9" rx="4.5" fill="var(--dv-metal)" />
        <rect x="34" y="424" width="492" height="102" rx="12" fill="var(--dv-metal-2)" /><rect x="34" y="424" width="492" height="22" fill="#000" opacity=".10" />
        <rect x="12" y="411" width="536" height="20" rx="10" fill="var(--dv-desk)" />

        {/* laptop, lid towards us, with stickers */}
        <rect x="316" y="341" width="102" height="68" rx="8" fill="var(--dv-lid)" /><rect x="308" y="406" width="118" height="6" rx="3" fill="var(--dv-metal)" />
        <g transform="rotate(-9 344 360)"><rect x="323" y="350" width="42" height="21" rx="6" fill="#5b4be0" stroke="#fff" strokeWidth="2.5" /><text x="344" y="365" textAnchor="middle" fontSize="13" fontWeight="700" fontFamily="var(--mono)" fill="#fff">{'</>'}</text></g>
        <circle cx="394" cy="361" r="12.5" fill="#fcd34d" stroke="#fff" strokeWidth="2.5" /><text x="394" y="367" textAnchor="middle" fontSize="17" fontWeight="700" fontFamily="var(--mono)" fill={INK}>λ</text>
        <g transform="rotate(12 366 390)"><path d="M356 383l-6-3M355 390h-7M356 397l-6 3M376 383l6-3M377 390h7M376 397l6 3M363 379l-3-5M369 379l3-5" stroke={INK} strokeWidth="2" strokeLinecap="round" /><ellipse cx="366" cy="390" rx="10" ry="11.5" fill="#fb7185" stroke="#fff" strokeWidth="2" /><path d="M366 380v21M358 384h16" stroke={INK} strokeWidth="1.8" /></g>

        {/* rubber duck */}
        <g className="dv-duck">
          <path d="M18 397c0-6 4-9 8-6 6 4 12 2 16-1h14c8 2 9 21-8 21H32c-9 0-14-6-14-14Z" fill="#fcc419" /><circle cx="49" cy="381" r="12.5" fill="#fcd34d" />
          <path d="M59 379c6-2 11 0 12 3-3 4-9 4-13 2Z" fill="#f08c2e" /><circle cx="53" cy="378" r="2" fill={INK} /><path d="M29 398c5 5 13 4 16-2" fill="none" stroke="#d99a0b" strokeWidth="2.5" strokeLinecap="round" />
        </g>

        {/* mug */}
        <g stroke={W} strokeWidth="3.5" strokeLinecap="round" fill="none">
          <path className="dv-steam" style={at(0)} d="M456 346c-6-8 6-14 0-24" /><path className="dv-steam" style={at(1)} d="M474 343c-6-8 6-14 0-24" />
        </g>
        <path d="M502 366h5a10 10 0 0 1 0 24h-5" fill="none" stroke="#d5daf5" strokeWidth="6" />
        <path d="M428 353h76v46a12 12 0 0 1-12 12h-52a12 12 0 0 1-12-12z" fill="#f4f5ff" /><rect x="428" y="352" width="76" height="6" rx="3" fill="var(--accent)" />
        <g fontSize="9.5" fontWeight="700" fontFamily="var(--mono)" fill={INK} textAnchor="middle"><text x="466" y="379" textLength="68">while(alive)</text><text x="466" y="394" fill="#5b4be0">code();</text></g>

        {/* plant */}
        <g transform="translate(248 81) scale(.8)"><g className="dv-plant"><path d="M350 388c-3-20-16-26-24-26 0 16 9 26 24 26Z" fill="#34b98a" /><path d="M350 388c0-23 11-33 21-35 4 19-4 34-21 35Z" fill="#4fd0a0" /></g><path d="M335 386h30l-4 26h-22z" fill="url(#dv)" /></g>

        {/* floating tags and platform icons */}
        {BADGES.map((b, n) => (
          <g key={b.id} transform={`translate(${b.x} ${b.y})`}><g className="dv-float" style={at(n)}>
            <rect x="-20" y="-20" width="40" height="40" rx="13" fill="var(--surface)" stroke="var(--line-strong)" /><path transform="translate(-10 -10) scale(.8333)" d={PATHS[b.id]} fill="var(--ink)" />
          </g></g>
        ))}
        <g className="dv-float" style={at(5)}><rect x="0" y="158" width="106" height="34" rx="17" fill="var(--surface)" stroke="var(--line-strong)" /><text x="53" y="180" textAnchor="middle" fontSize="14" fontWeight="600" fontFamily="var(--mono)" fill="var(--primary)">O(n log n)</text></g>
        <g className="dv-toast"><rect x="350" y="134" width="148" height="48" rx="16" fill="#0f9f6e" /><circle cx="375" cy="158" r="12" fill="#fff" /><path d="m369.5 158.5 4 4 7.5-8" fill="none" stroke="#0f9f6e" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" /><text x="396" y="164" fontSize="17" fontWeight="650" fontFamily="var(--sans)" fill="#fff">Accepted</text></g>
      </svg>
    </div>
  );
}
