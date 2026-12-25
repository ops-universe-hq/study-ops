import { StrictMode } from 'react';
import { createRoot, hydrateRoot } from 'react-dom/client';
import App from './App';
import { seed } from './lib/solution';
import '@fontsource-variable/geist';
import '@fontsource-variable/geist-mono';
import './styles.css';

// Built pages already hold their HTML, and a problem page its code too, so React takes them over.
// The dev server starts empty.
const root = document.getElementById('root')!, app = <StrictMode><App /></StrictMode>;
const own = document.getElementById('solution');
if (own) seed(own.dataset.id!, JSON.parse(own.textContent!));
if (root.childElementCount) hydrateRoot(root, app);
else createRoot(root).render(app);
