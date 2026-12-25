// Stands in for the website's generated/problems.json; see vite.config.ts.
import bundled from '@site/data/generated/problems.json';
import { downloadedRows } from './library';

export default downloadedRows() ?? bundled;
