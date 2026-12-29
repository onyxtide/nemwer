/** The ten kinds of exercise (docs/exercises.md). */
import type { ComponentType } from 'preact';
import type { Exercise } from '../../lib/content';
import type { Props } from './common';
import { ChoiceParts } from './choice';
import { ExploreParts } from './explore';
import { FillParts } from './fill';
import { FormulaParts } from './formula';
import { LabelParts } from './label';
import { NumberParts } from './number';
import { OrderParts } from './order';
import { PredictParts } from './predict';
import { SortParts } from './sort';
import { SpotParts } from './spot';

const PARTS: { [T in Exercise['type']]: ComponentType<Props<Extract<Exercise, { type: T }>>> } = {
  choice: ChoiceParts,
  predict: PredictParts,
  number: NumberParts,
  formula: FormulaParts,
  fill: FillParts,
  order: OrderParts,
  sort: SortParts,
  label: LabelParts,
  spot: SpotParts,
  explore: ExploreParts,
};

export function Parts(props: Props<Exercise>) {
  const Kind = PARTS[props.exercise.type] as ComponentType<Props<Exercise>>;
  return <Kind {...props} />;
}
