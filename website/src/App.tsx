import { useState } from 'react';
import Header from './components/Header';
import Footer from './components/Footer';
import BackToTop from './components/BackToTop';
import Home from './pages/Home';
import ProblemPage from './pages/ProblemPage';
import Downloads from './pages/Downloads';
import Policies from './pages/Policies';
import Pricing from './pages/Pricing';
import Contact from './pages/Contact';
import Submit from './pages/Submit';
import Thanks from './pages/Thanks';
import { EMPTY, type Filters } from './lib/filters';
import { useRoute, useTheme } from './lib/hooks';

export default function App() {
  const route = useRoute();
  const [theme, setTheme] = useTheme();
  // Filters live here so the header's global search can set them too.
  const [filters, setFilters] = useState<Filters>(EMPTY);

  return (
    <>
      <Header view={route.view} theme={theme} setTheme={setTheme} filters={filters} setFilters={setFilters} />
      {route.view === 'problem' ? <ProblemPage problem={route.problem} filters={filters} />
        : route.view === 'downloads' ? <Downloads />
        : route.view === 'pricing' ? <Pricing />
        : route.view === 'contact' ? <Contact />
        : route.view === 'submit' ? <Submit />
        : route.view === 'thanks' ? <Thanks />
        : route.view === 'terms' || route.view === 'privacy' || route.view === 'refunds' ? <Policies id={route.view} />
        : <Home filters={filters} setFilters={setFilters} />}
      <Footer theme={theme} setTheme={setTheme} setFilters={setFilters} />
      <BackToTop />
    </>
  );
}
