/** A drawing with a number on some of its parts. */
import type { ComponentChildren } from 'preact';
import { useLayoutEffect, useRef, useState } from 'preact/hooks';
import type { Picture } from '../lib/content';
import { Drawing } from './visual';

export function Points({ picture, parts, point }: { picture: Picture; parts: string[]; point: (n: number, at: { left: string; top: string }) => ComponentChildren }) {
  const box = useRef<HTMLDivElement>(null);
  const [spots, put] = useState<({ left: string; top: string } | null)[]>([]);
  useLayoutEffect(() => {
    const frame = box.current!.getBoundingClientRect();
    put(
      parts.map((part) => {
        const shape = box.current!.querySelector(`[data-part="${CSS.escape(part)}"]`)?.getBoundingClientRect();
        if (!shape || !frame.width) return null;
        return { left: `${(((shape.left + shape.width / 2 - frame.left) / frame.width) * 100).toFixed(2)}%`, top: `${(((shape.top + shape.height / 2 - frame.top) / frame.height) * 100).toFixed(2)}%` };
      }),
    );
  }, [picture]);
  return (
    <div class="points" ref={box}>
      <Drawing picture={picture} />
      {parts.map((_, n) => spots[n] && point(n, spots[n]!))}
    </div>
  );
}
