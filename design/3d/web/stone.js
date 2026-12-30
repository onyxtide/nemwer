/**
 * The stone figures in three.js: the light they stand in, the view of their poster, and raw stone that gets polished.
 *
 *   renderer.toneMapping = THREE.NeutralToneMapping;
 *   scene.environment = stoneLight(renderer);
 *   const { scene: figure, cameras } = await new GLTFLoader().loadAsync('model.glb');
 *   startAt(camera, cameras[0], width / height);
 *   polish(figure, model.polish, polishedParts(known, ideas, model.polish.length));
 */
import * as THREE from 'three';

/**
 * The room that the facets mirror. That is where their glitter comes from, so the figures need no other lamps.
 * The lamps stand where they do in nemwer3d/studio.py: a warm one in front on the left, a cool one on the right, a
 * white one behind, a blue and a golden one that catch the edges, and a small one for the glint in the eyes.
 */
export function stoneLight(renderer) {
  const room = new THREE.Scene();
  const glowing = (rgb, power, side) => new THREE.MeshBasicMaterial({ color: new THREE.Color(...rgb).multiplyScalar(power), side });
  room.add(new THREE.Mesh(new THREE.SphereGeometry(30, 32, 16), glowing([0.8, 0.88, 1], 0.55, THREE.BackSide)));
  const lamp = (rgb, watt, size, ...place) => {
    const panel = new THREE.Mesh(new THREE.PlaneGeometry(size, size), glowing(rgb, watt / (Math.PI * size * size), THREE.DoubleSide));
    panel.position.set(...place);
    panel.lookAt(0, 0, 0);
    room.add(panel);
  };
  lamp([1, 0.96, 0.9], 620, 3.2, -4, 6, 4.5);
  lamp([0.82, 0.9, 1], 170, 4, 5.5, 2.2, 3.5);
  lamp([1, 1, 1], 420, 2.4, 2.5, 5, -5);
  lamp([0.55, 0.75, 1], 380, 1.6, -3.2, 2, -3.2);
  lamp([1, 0.78, 0.42], 420, 1, 3.8, 0.3, -1.6);
  lamp([1, 1, 1], 170, 0.8, -0.6, 3.1, 6);
  const maker = new THREE.PMREMGenerator(renderer);
  const { texture } = maker.fromScene(room, 0, 0.1, 60);
  maker.dispose();
  room.traverse((thing) => {
    thing.geometry?.dispose();
    thing.material?.dispose();
  });
  return texture;
}

/**
 * Puts a camera where the poster was taken from, so that the model takes its place without a jump.
 * `poster` is the camera in the file, `aspect` the width of the canvas divided by its height. A canvas of another
 * shape shows at least what the poster shows.
 */
export function startAt(camera, poster, aspect) {
  poster.updateWorldMatrix(true, false);
  poster.matrixWorld.decompose(camera.position, camera.quaternion, camera.scale);
  const up = Math.tan(THREE.MathUtils.degToRad(poster.fov / 2)) * Math.max(1, poster.aspect / aspect);
  camera.fov = THREE.MathUtils.radToDeg(2 * Math.atan(up));
  camera.aspect = aspect;
  camera.updateProjectionMatrix();
}

const raw = (name, color, roughness, metalness, envMapIntensity) =>
  new THREE.MeshStandardMaterial({ name, color, roughness, metalness, envMapIntensity, side: THREE.DoubleSide });
const RAW = {
  stone: raw('raw-stone', '#1E2C49', 0.68, 0, 0.62),
  line: raw('raw-line', '#4A4534', 0.7, 0.2, 0.7),
  eye: raw('shut-eye', '#142341', 0.6, 0, 0.6),
};
const rawFor = { lapis: RAW.stone, gold: RAW.line, citrine: RAW.eye, night: RAW.eye, glint: RAW.eye };

/** Polishes the first `done` parts and leaves the others raw. `parts` is the list `polish` in model.yaml. */
export function polish(figure, parts, done) {
  parts.forEach((name, i) => {
    const part = figure.getObjectByName(name);
    if (!part) throw new Error(`The model has no part called ${name}`);
    part.traverse((mesh) => {
      if (!mesh.isMesh) return;
      mesh.userData.polished ??= mesh.material;
      mesh.material = i < done ? mesh.userData.polished : (rawFor[mesh.userData.polished.name] ?? RAW.stone);
    });
  });
}

/** How many parts are polished when somebody knows some of the ideas of a chapter. */
export const polishedParts = (known, ideas, parts) => Math.floor((known * parts) / ideas);

/** The place of a step on the sheet stages.webp, which has six views in a row, as a CSS background-position. */
export function stagePosition(done, parts) {
  const rows = Math.ceil((parts + 1) / 6);
  return `${((done % 6) / 5) * 100}% ${rows > 1 ? (Math.floor(done / 6) / (rows - 1)) * 100 : 0}%`;
}
