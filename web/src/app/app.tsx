import { Footer, Header, Tabs } from './frame';
import { busy, query, view } from './router';

export function App() {
  const now = view.value;
  if (!now) return null;
  const { route, page, data } = now;
  const Content = page.default;
  const frame = (typeof page.frame === 'function' ? page.frame() : page.frame) ?? 'app';
  return (
    <>
      <a class="skip" href="#main">
        Skip to the content
      </a>
      {busy.value && <div class="busy" role="progressbar" aria-label="Loading" />}
      {frame !== 'none' && <Header site={frame === 'site'} />}
      <main id="main" tabIndex={-1} class={`page-${route.name}`}>
        <Content key={[route.name, ...Object.values(route.params), query.value].join(' ')} data={data} params={route.params} />
      </main>
      {(frame === 'app' || frame === 'site') && <Footer />}
      {(frame === 'app' || frame === 'menu') && <Tabs />}
    </>
  );
}
