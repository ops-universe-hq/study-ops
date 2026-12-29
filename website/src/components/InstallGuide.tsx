import { useState } from 'react';
import { BROWSERS, extDownload } from '../data/site';
import { copyText } from '../lib/hooks';

const ADDRESS = 'chrome://extensions';

/** Adding the extension from its ZIP file, one small picture per step. */
export default function InstallGuide() {
  const [copied, setCopied] = useState(false);
  const zip = BROWSERS.find(b => b.id === 'chrome')!.zip!;
  const copy = () => copyText(ADDRESS, () => {
    setCopied(true);
    setTimeout(() => setCopied(false), 1600);
  });
  return (
    <section className="ig" id="install" aria-labelledby="ig-title">
      <div className="ig-head">
        <h3 id="ig-title">Add it to Chrome in 4 steps</h3>
        <p>It isn't in the store yet, so you add it by hand. You only do this once.</p>
      </div>
      <ol>
        <li>
          <div className="ig-pic" aria-hidden="true"><span className="ig-file">.zip</span><i className="ig-arrow" /><span className="ig-folder" /></div>
          <h4>Download and unzip</h4>
          <p>Put the folder somewhere you will keep it. Chrome runs the extension from there.</p>
          <a className="btn primary" href={extDownload(zip)}>Download .zip</a>
        </li>
        <li>
          <div className="ig-pic" aria-hidden="true"><span className="ig-bar">{ADDRESS}</span></div>
          <h4>Open the extensions page</h4>
          <p>Copy this address, paste it into a new tab and press Enter.</p>
          <button type="button" className="btn ghost" onClick={copy} aria-label={`Copy ${ADDRESS}`}><span aria-live="polite">{copied ? 'Copied' : 'Copy address'}</span></button>
        </li>
        <li>
          <div className="ig-pic" aria-hidden="true"><span className="ig-switch">Developer mode<i /></span></div>
          <h4>Turn on Developer mode</h4>
          <p>The switch is at the top right of that page.</p>
        </li>
        <li>
          <div className="ig-pic" aria-hidden="true"><span className="ig-load">Load unpacked</span><i className="ig-arrow" /><span className="ig-folder" /></div>
          <h4>Load the folder</h4>
          <p>Choose <b>Load unpacked</b> and pick the folder you unzipped. Setup then opens by itself.</p>
        </li>
      </ol>
      <div className="ig-update">
        <p><b>Already have it?</b> Unzip the new version over the same folder, then press the reload button on its card on the extensions page and refresh any open problem pages.</p>
        <p><b>Don't remove the old one first.</b> That deletes the solutions it saved.</p>
      </div>
    </section>
  );
}
