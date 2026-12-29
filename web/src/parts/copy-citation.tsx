/** Accessible citation copy button with clipboard fallback and polite live-region feedback. */
import { useEffect, useRef, useState } from 'preact/hooks';
import type { Work } from '../lib/content';
import { formatCitation } from '../lib/works';
import { Icon } from './icon';

let lastMessage = '';

function legacyCopy(text: string): boolean {
  const previousFocus = document.activeElement instanceof HTMLElement ? document.activeElement : null;
  const field = Object.assign(document.createElement('textarea'), { value: text });
  field.setAttribute('readonly', '');
  field.style.cssText = 'position:fixed;inset-block-start:0;opacity:0';
  document.body.append(field);
  field.select();
  try {
    return document.execCommand('copy');
  } catch {
    return false;
  } finally {
    field.remove();
    previousFocus?.focus({ preventScroll: true });
  }
}

export function CopyCitation({ work }: { work: Work }) {
  const [status, setStatus] = useState('');
  const [copied, setCopied] = useState(false);
  const [failed, setFailed] = useState(false);
  const timer = useRef<number>(0);

  useEffect(() => () => window.clearTimeout(timer.current), []);

  const copy = async () => {
    const text = formatCitation(work);
    let ok = false;
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(text);
        ok = true;
      } else {
        ok = legacyCopy(text);
      }
    } catch {
      ok = legacyCopy(text);
    }

    window.clearTimeout(timer.current);
    let message = ok ? 'Copied citation' : 'Copy failed';
    if (message === lastMessage) message += '\u00A0'; // ensure repeat announcements in VoiceOver
    lastMessage = message;

    setCopied(ok);
    setFailed(!ok);
    setStatus('');
    requestAnimationFrame(() => setStatus(message));
    timer.current = window.setTimeout(() => {
      setCopied(false);
      setFailed(false);
      setStatus('');
    }, 2200);
  };

  return (
    <span class="copy-cite">
      <button
        type="button"
        class="link copy-cite-btn"
        data-copied={copied ? '' : undefined}
        data-failed={failed ? '' : undefined}
        onClick={() => void copy()}
      >
        {copied ? (
          <Icon name="check" size={18} />
        ) : (
          <span class="icon" aria-hidden="true" style={{ width: '18px', height: '18px' }}>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <rect x="9" y="9" width="13" height="13" rx="2" />
              <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1" />
            </svg>
          </span>
        )}
        Copy citation
      </button>
      <span class="copy-cite-tip small soft" role="status" aria-live="polite">
        {status}
      </span>
    </span>
  );
}
