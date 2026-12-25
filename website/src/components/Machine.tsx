import { useEffect, useRef, useState } from 'react';
import AppIcon from './AppIcon';
import Logo from './Logo';

const PLAY_MS = 5000;
const CODE = [[14, 26], [22, 18, 12], [30, 24], [30, 14, 20], [38, 30], [30, 22], [22, 16]];

// The study-ops window, small enough that text would be unreadable, so lines stand in for it.
function Win({ mac }: { mac: boolean }) {
  return (
    <div className="mc-win">
      <div className={'mc-bar' + (mac ? ' mac' : '')}><span className="mc-dots"><i /><i /><i /></span><b>study-ops</b></div>
      <div className="mc-body">
        <div className="mc-side"><Logo /><i className="on" /><i /><i /><i /></div>
        <div className="mc-list">{[0, 1, 2, 3, 4].map(i => <span key={i} className={i === 1 ? 'on' : ''}><i /><i /></span>)}</div>
        <div className="mc-code">{CODE.map(([pad, ...bits], i) => (
          <span key={i} style={{ '--i': i, paddingLeft: `${pad - 14}%` } as React.CSSProperties}>{bits.map((w, j) => <i key={j} style={{ width: `${w}%` }} />)}</span>
        ))}</div>
      </div>
    </div>
  );
}

function Screen({ mac }: { mac: boolean }) {
  return (
    <div className="mc-screen">
      {mac && <div className="mc-menu"><AppIcon id="mac" /><i /><i /><i /></div>}
      <Win mac={mac} />
      <div className={mac ? 'mc-dock' : 'mc-task'}>
        {!mac && <AppIcon id="windows" />}
        <i /><i /><i /><span className="mc-launch"><Logo /></span><i />
      </div>
      <div className="mc-boot"><AppIcon id={mac ? 'mac' : 'windows'} />{mac ? <span className="mc-progress"><i /></span> : <span className="mc-spin" />}</div>
    </div>
  );
}

const Keys = ({ rows, cols }: { rows: number; cols: number }) => (
  <div className="mc-keys" style={{ '--cols': cols } as React.CSSProperties}>{Array.from({ length: rows * cols }, (_, i) => <i key={i} />)}</div>
);

// A MacBook that opens, or a Windows PC that powers on, then launches study-ops. Decorative.
// The styles hold the finished picture and the animations only play up to it, so it still
// looks right with reduced motion. It plays once in view, and again on hover or tap.
export default function Machine({ id }: { id: 'mac' | 'windows' }) {
  const ref = useRef<HTMLDivElement>(null);
  const started = useRef(0);
  const [run, setRun] = useState(0);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const start = () => { started.current = Date.now(); setRun(1); };
    if (!('IntersectionObserver' in window)) return start();
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { start(); io.disconnect(); } }, { threshold: 0.55 });
    io.observe(el);
    return () => io.disconnect();
  }, []);
  const replay = () => {
    if (!started.current || Date.now() - started.current < PLAY_MS) return;
    started.current = Date.now();
    setRun(n => n + 1);
  };
  return (
    <div className={`machine ${id}${run ? '' : ' wait'}`} ref={ref} onPointerEnter={replay} aria-hidden="true">
      <div className="mc-scene" key={run}>
        {id === 'mac' ? <>
          <div className="mc-shadow" />
          <div className="mb-base"><Keys rows={5} cols={14} /><div className="mb-pad" /></div>
          <div className="mb-edge" />
          <div className="mb-lid"><div className="mb-back"><AppIcon id="mac" /></div><div className="mb-front"><Screen mac /></div></div>
        </> : <>
          <div className="mc-shadow" />
          <div className="pc-stand" /><div className="pc-foot" />
          <div className="pc-monitor"><Screen mac={false} /></div>
          <div className="pc-tower"><b className="pc-power" /><div className="pc-glass"><span className="pc-fan" /><span className="pc-fan" /></div></div>
          <div className="pc-board"><Keys rows={4} cols={15} /></div>
          <div className="pc-mouse" />
        </>}
      </div>
    </div>
  );
}
