import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource-variable/geist';
import '@fontsource-variable/geist-mono';
import '@site/styles.css';
import './desktop.css';
import { openLibrary } from './library';

openLibrary()
  .catch(console.error) // the library inside the app still works
  .then(() => import('./App'))
  .then(({ default: App }) => createRoot(document.getElementById('root')!).render(<StrictMode><App /></StrictMode>));
