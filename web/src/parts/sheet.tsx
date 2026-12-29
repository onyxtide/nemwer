import type { ComponentChildren } from 'preact';
import { useEffect, useRef } from 'preact/hooks';
import { Icon } from './icon';

/** Something that opens above the page: a sheet from below on a phone, a card on a wide screen. */
export function Sheet({ title, onClose, children, action, side = false }: { title: string; onClose: () => void; children: ComponentChildren; action?: ComponentChildren; side?: boolean }) {
  const box = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    const dialog = box.current!;
    dialog.showModal();
    return () => dialog.close();
  }, []);
  const close = () => box.current?.close(); // the browser puts the focus back to where it was
  return (
    <dialog ref={box} class={`sheet ${side ? 'side' : ''}`} aria-labelledby="sheet-title" onClose={onClose} onClick={(event) => event.target === event.currentTarget && close()}>
      <div class="sheet-body">
        <div class="sheet-top">
          <h2 id="sheet-title">{title}</h2>
          {action}
          <button type="button" class="round" aria-label="Close" onClick={close}>
            <Icon name="close" />
          </button>
        </div>
        {children}
      </div>
    </dialog>
  );
}
