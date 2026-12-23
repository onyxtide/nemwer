"""Makes the pictures and the light 3D file of a figure. README.md explains the steps for a new one.

    python make.py cat poster          polished stone, as lessons show it
    python make.py cat raw             raw stone, before the first idea is learned
    python make.py cat stages          a sheet with every step from raw to polished
    python make.py cat model           model.glb, for phones and browsers
    python make.py cat alive           the living animal, the reward at the end
    python make.py cat turn            a sheet with 24 views round the living animal
    python make.py cat all             all of these

Put a folder after them to choose where the files go; without one it is out/<id of the figure>. --quick makes small
pictures with some noise, for trying things out."""

import argparse
import importlib
import tempfile
import time
from pathlib import Path

from nemwer3d import fur, glb, pictures, studio
from nemwer3d.kit import Kit

HERE = Path(__file__).parent
STAGE, ACROSS, TURN = (400, 500), 6, 24  # the size of one view on a sheet, views in a row, views round the living animal


def film(figure, size, samples, quick, **look):
    """camera and lamps of a figure"""
    if quick:
        size, samples = tuple(x // 2 for x in size), samples // 4
    studio.stage(look.pop("camera", figure.CAMERA), size, samples, **look)


def stone(figure, png, size, samples, quick, done=None, shot=None):
    """a picture of the stone with `done` polished parts. A figure can have more than one `shot`"""
    studio.empty_scene()
    kit = Kit(getattr(figure, "part", None), getattr(figure, "PARTS", ()), done)
    shot = shot or {}
    shot.get("build", figure.build)(kit)
    camera = shot.get("camera", figure.CAMERA)
    lamps = getattr(figure, "LAMPS", None) or studio.stone_lamps(camera)
    film(figure, size, samples, quick, camera=camera, lamps=lamps, **getattr(figure, "LOOK", {}))
    studio.shoot(png)


def living(figure, quick):
    studio.empty_scene()
    figure.build(quick)
    film(figure, studio.UPRIGHT, 110, quick, lamps=figure.LAMPS, **figure.LOOK)
    fur.film()


def make(name, what, folder, quick):
    start = time.time()
    figure = importlib.import_module(f"figures.{name}")
    alive = importlib.import_module(f"figures.{name}_alive") if (HERE / "figures" / f"{name}_alive.py").exists() else None
    shots = getattr(figure, "SHOTS", {})
    size = getattr(figure, "SIZE", studio.UPRIGHT)
    folder = Path(folder or HERE / "out" / figure.ID)
    folder.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        if what == "model":
            studio.empty_scene()
            parts = getattr(figure, "PARTS", [])
            kit = glb.LightKit(getattr(figure, "part", None), parts)
            figure.build(kit)
            for nodes in figure.shadows(kit) if hasattr(figure, "shadows") else [kit.nodes]:
                glb.shade(nodes, getattr(figure, "REACH", 0.6))
            movement = getattr(figure, "moves", None), getattr(figure, "CLIP", "move")
            glb.write(folder / "model.glb", figure.ID, kit, *movement, figure.CAMERA, size, parts)
        elif what == "poster" or what in shots:
            stone(figure, t / "a.png", size, 150, quick, shot=shots.get(what))
            pictures.convert(t / "a.png", folder / f"{what}.webp")
        elif what == "raw":
            stone(figure, t / "a.png", size, 150, quick, done=0)
            pictures.convert(t / "a.png", folder / "raw.webp")
        elif what == "stages":
            views = [t / f"{i:02d}.png" for i in range(len(figure.PARTS) + 1)]
            for i, png in enumerate(views):
                stone(figure, png, STAGE, 90, quick, done=i)
            pictures.sheet(views, ACROSS, folder / "stages.webp")
        elif alive is None:
            raise SystemExit(f"{name} has no living version yet: figures/{name}_alive.py is missing")
        elif what == "alive":
            living(alive, quick)
            studio.shoot(t / "a.png")
            pictures.convert(t / "a.png", folder / "alive.webp")
        elif what == "turn":
            living(alive, quick)
            views = [t / f"{i:02d}.png" for i in range(TURN)]
            studio.walk_round(views, (250, 312) if quick else (500, 625), 12 if quick else 44)
            pictures.sheet(views, ACROSS, folder / "alive-turn.webp")
    print(f"{name} {what}: {time.time() - start:.0f} seconds")


def everything(name):
    """all that can be made of a figure"""
    figure = importlib.import_module(f"figures.{name}")
    alive = (HERE / "figures" / f"{name}_alive.py").exists()
    return (
        ["poster", *getattr(figure, "SHOTS", {})]
        + (["raw", "stages"] if hasattr(figure, "PARTS") else [])
        + ["model"]
        + (["alive", "turn"] if alive else [])
    )


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("figure")
    a.add_argument("what")
    a.add_argument("folder", nargs="?")
    a.add_argument("--quick", action="store_true")
    a = a.parse_args()
    for what in everything(a.figure) if a.what == "all" else a.what.split(","):
        make(a.figure, what, a.folder, a.quick)
