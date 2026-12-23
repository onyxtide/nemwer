import './styles/index.css';
import { effect } from '@preact/signals';
import { hydrate, render } from 'preact';
import { App } from './app/app';
import { source } from './app/data';
import { isLight } from './app/frame';
import { prepare, startRouter, view } from './app/router';
import { ready, settings, startStore } from './app/store';

async function start() {
  const box = document.getElementById('app')!;
  source.put(JSON.parse(document.getElementById('data')?.textContent ?? '{}'));
  view.value = await prepare(location.pathname);

  // The first drawing is the same one that the server made. What this browser remembers comes right after it.
  if (box.firstElementChild) hydrate(<App />, box);
  else {
    render(<App />, box);
    document.title = view.value.page.head(view.value.data, view.value.route.params).title;
  }
  startRouter();
  startStore();

  const root = document.documentElement;
  effect(() => {
    if (!ready.value) return;
    const { look, still, size } = settings.value;
    if (look === 'dark') delete root.dataset.look;
    else root.dataset.look = look;
    if (still) root.dataset.still = '';
    else delete root.dataset.still;
    root.style.setProperty('--size', `${size / 16}rem`);
    root.dataset.ready = '';
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', isLight() ? '#e3eefa' : '#14264a');
  });
}

void start();
