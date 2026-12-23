# How the 3D figures are made

One recipe makes all [figures](../figures.md), so that they look like a family. The scripts build each figure from simple shapes, cut it into facets and lay gold wires along the edges. Then they take its pictures and write a light 3D file for phones and browsers. Nothing is modelled by hand, and no model comes from outside.

## Start

You need [Python](https://www.python.org) 3.13. Blender comes as a Python package.

```sh
cd design/3d
python3.13 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python make.py cat poster --quick
```

`--quick` makes small pictures with some noise, for trying things out. The files go to `out/`, which stays out of the repository, or to a folder that you name at the end of the line.

| Command | File | What it is | Time |
| --- | --- | --- | --- |
| `python make.py cat model` | `model.glb` | The light 3D file | 3 s |
| `python make.py cat poster` | `poster.webp` | The polished stone | 1 min |
| `python make.py cat raw` | `raw.webp` | The raw stone, before the first idea is learned | 1 min |
| `python make.py cat stages` | `stages.webp` | Every step from raw to polished on one sheet, six in a row | 2 min |
| `python make.py cat alive` | `alive.webp` | The living animal | 8 min |
| `python make.py cat turn` | `alive-turn.webp` | The living animal from 24 sides on one sheet, six in a row | 25 min |

The times are for a computer with four cores and no graphics card. A picture of the box or of the cell takes about 2 minutes. `all` makes everything a figure has.

| Figure | Its parts | More pictures |
| --- | --- | --- |
| [`cat`](figures/cat.py), with [`cat_alive`](figures/cat_alive.py) | 11 | |
| [`rabbit`](figures/rabbit.py) | 10 | |
| [`cat_in_box`](figures/cat_in_box.py), the scene of a lesson | It moves | `awake`, `asleep`, `closed` |
| [`cell`](figures/cell.py), an animal cell | They carry the names of what they show | |
| [`bull`](figures/bull.py), the Nemwer bull | 12 | `front` and `sun`, for the goal of the day |

## A new animal

1. **Choose the pose.** The animal must be easy to recognise from its outline alone, with the face towards us. It stands on the floor (`z = 0`), looks towards `-y` and is about 2.5 units high. Every animal wears a small sun.
2. **Copy the closest figure** in [`figures/`](figures/) and change its shapes. A shape says how far a point is from its surface, so `blend` can let a leg grow out of a body. One call of `kit.facet` cuts one piece into facets. A head has 120 to 170 corners, a body 150 to 190, a leg 35 to 45. Use `weight` to make the facets smaller where the shape is fine, such as round the muzzle.
3. **Set the `CAMERA`** so that the animal fills the frame of 1000 × 1250 with a little space round it. All pictures of an animal and its 3D file share this camera. That is how one can fade into the next.
4. **Name the parts.** `PARTS` lists 9 to 13 of them from the feet up, with the eyes last, and `part` says for each point of a piece which part it belongs to. Every part must be visible in the main view, or somebody learns an idea and sees nothing change. A tail at the back shines together with its neighbour.
5. **Look at it**, first on `#14264A` and then on `#E3EEFA`, with `poster`, `raw` and `stages`. Then make the `model` and open it as described [below](#on-phones-and-on-the-web).
6. **Bring it to life** in `figures/<name>_alive.py`. Shapes with toes and eyelids take the place of the facets, in the same pose at the same place. [`fur.py`](nemwer3d/fur.py) grows the hairs: `density` says where they stand close, and `coat` how long each one is, which way it lies and what colour it has. Feathers, scales, shells and wet skin still need a module of their own.
7. **Put it into the library.** `model.glb`, the pictures and a `model.yaml` go to `assets/models/<name>/`. [The format](../../docs/format.md#3d-models) explains each file, and `uv run nemwer check` looks at all of them.

For a scientific model, take the arrangement, the number of parts and their names from a source, say what is simplified, and leave out everything that would give it a character. The source goes into `model.yaml`.

## What is where

| File | What it does |
| --- | --- |
| [`make.py`](make.py) | The one command for everything |
| [`nemwer3d/shapes.py`](nemwer3d/shapes.py) | Soft shapes and how they grow together |
| [`nemwer3d/facets.py`](nemwer3d/facets.py) | Cuts a shape into even facets and finds their edges |
| [`nemwer3d/kit.py`](nemwer3d/kit.py) | What every figure is made of: facets, wires, set stones, eyes and the sun |
| [`nemwer3d/looks.py`](nemwer3d/looks.py) | Colours and materials |
| [`nemwer3d/studio.py`](nemwer3d/studio.py) | The camera and the lamps |
| [`nemwer3d/fur.py`](nemwer3d/fur.py) | Fur, hair by hair |
| [`nemwer3d/glb.py`](nemwer3d/glb.py) | The light 3D file, with fewer triangles and painted shadows |
| [`nemwer3d/pictures.py`](nemwer3d/pictures.py) | Turns pictures into WebP files that are small enough |
| [`web/stone.js`](web/stone.js) | The same light and the raw stone for [three.js](https://threejs.org) |
| [`web/view.html`](web/view.html) | A page to look at a 3D file and to polish it part by part |

## On phones and on the web

A 3D file holds the polished figure, at most 50,000 triangles and 2 MB, without textures or compression. Its materials have fixed names, `lapis`, `gold`, `citrine`, `night` and `glint`, and by these names `polish` in [`stone.js`](web/stone.js) knows what each piece looks like when it is raw. The camera of the poster is in the file as well, so the model can take the place of its picture without a jump.

Don't load a 3D file for every animal in a list or in the profile. `stages.webp` shows each step as a picture, and `stagePosition` finds the right one.

To look at a file, start a small server in the folder `design` and open [this page](http://localhost:8000/3d/web/view.html?model=../out/cat/model.glb):

```sh
python -m http.server
```

## Good to know

- **Holes in a piece** mean that the corners given to `kit.facet` are too close. They must lie outside the shape on every side.
- **Pieces look alike on the left and on the right** only while they stand in the middle. Give a leg or an ear `symmetric=False`, and turn the head with `place` after it is cut.
- **Eyes** have to stand out of the head with every corner, or a cheek swallows them. `side` and `tilt` of `kit.eyes` turn them.
- **Shadows** under the chin and between the legs are painted into the facets, because phones don't draw them. In a scene that moves, `shadows` lists what gets shaded together, so that a lid leaves no shadow behind.
- **The same input gives the same file.** All chance comes from fixed seeds.
