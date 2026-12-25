// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { holdFocus, passFocus } from '../../src/player/focus';

let exercise: HTMLElement;
let check: HTMLButtonElement;
const tile = (name: string) => [...exercise.querySelectorAll('button')].find((one) => one.textContent === name)!;
const now = () => document.activeElement!.textContent;

beforeEach(() => {
  document.body.innerHTML = `
    <form><ol class="slots"><li></li></ol><div class="tiles"><button>One</button><button>Two</button><button>Three</button></div></form>
    <button id="check">Check</button>`;
  exercise = document.querySelector('form')!;
  check = document.querySelector('#check')!;
});

describe('the focus, when the tile that had it goes away', () => {
  it('goes to the tile that takes its place', () => {
    tile('Two').focus();
    const held = holdFocus(exercise);
    tile('Two').remove();
    passFocus(held, exercise, check);
    expect(now()).toBe('Three');
  });

  it('starts again with the first one after the last one', () => {
    tile('Three').focus();
    const held = holdFocus(exercise);
    tile('Three').remove();
    passFocus(held, exercise, check);
    expect(now()).toBe('One');
  });

  it('passes over tiles that are used up', () => {
    tile('One').focus();
    const held = holdFocus(exercise);
    tile('One').disabled = tile('Two').disabled = true;
    passFocus(held, exercise, check);
    expect(now()).toBe('Three');
  });

  it('goes to the button below when nothing is left to choose', () => {
    tile('One').focus();
    const held = holdFocus(exercise);
    exercise.querySelector('.tiles')!.remove();
    passFocus(held, exercise, check);
    expect(now()).toBe('Check');
  });

  it('goes to the tiles when an answer is taken out again', () => {
    exercise.querySelector('li')!.innerHTML = '<button>Zero</button>';
    tile('Zero').focus();
    const held = holdFocus(exercise);
    exercise.querySelector('li')!.innerHTML = '';
    passFocus(held, exercise, check);
    expect(now()).toBe('One');
  });

  it('stays where it is as long as it can', () => {
    tile('One').focus();
    passFocus(holdFocus(exercise), exercise, check);
    expect(now()).toBe('One');
  });

  it('is left alone when it was somewhere else, as after a tap on an iPhone', () => {
    const held = holdFocus(exercise);
    tile('One').remove();
    passFocus(held, exercise, check);
    expect(document.activeElement).toBe(document.body);
  });
});
