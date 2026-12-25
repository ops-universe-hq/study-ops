import { LIVE_PLATFORMS } from '../data/site';
import { TOPIC_PAGES } from '../data/topics';
import { platformPath, to, topicPath } from '../lib/url';

// Plain links to every platform and topic page, for visitors and for search engines to follow.
export default function TopicLinks({ skip, label = 'Browse by platform or topic' }: { skip?: string; label?: string }) {
  return (
    <nav className="topic-links" aria-label={label}>
      <h3>{label}</h3>
      <ul className="tags">
        {LIVE_PLATFORMS.map(p => p.id !== skip && <li className="pat" key={p.id}><a href={to(platformPath(p.id))}>{p.name}</a></li>)}
        {TOPIC_PAGES.map(t => t.slug !== skip && <li key={t.slug}><a href={to(topicPath(t.slug))}>{t.name}</a></li>)}
      </ul>
    </nav>
  );
}
