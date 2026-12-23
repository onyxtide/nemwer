"""One photo studio for all figures: the same lamps, the same film, a transparent background."""

import math
from dataclasses import dataclass

import bpy
from mathutils import Vector


@dataclass
class Camera:
    """Where the camera stands. The raw stone, the polished stone and the living animal of a figure share one camera,
    so that the living animal appears exactly where the stone was"""

    target: tuple  # the point it looks at
    distance: float
    around: float  # degrees to the side, 0 is straight in front
    up: float  # degrees above the floor
    lens: float  # millimetres. Long lenses flatten the picture, as in a portrait

    def place(self):
        a, e = math.radians(self.around), math.radians(self.up)
        return Vector(self.target) + Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * self.distance


UPRIGHT, WIDE = (1000, 1250), (1400, 1120)


def empty_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def group(name, parent=None):
    o = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(o)
    if parent:
        o.parent = parent
    return o


def lamp(at, look, power, size, colour=(1, 1, 1)):
    l = bpy.data.lights.new("lamp", "AREA")
    l.energy, l.size, l.color = power, size, colour
    o = bpy.data.objects.new("lamp", l)
    o.location = at
    o.rotation_euler = (Vector(look) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.collection.objects.link(o)
    return o


def stage(camera, size=UPRIGHT, samples=150, exposure=-0.1, scale=1.0, lamps=()):
    """camera, film and the three lamps that every picture has: a warm one in front on the left, a cool one on the
    right, a white one behind. `scale` moves them further away for a big scene, `lamps` adds some of its own"""
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = samples
    s.cycles.use_denoising = True
    s.cycles.denoiser = "OPENIMAGEDENOISE"
    s.cycles.max_bounces = 8
    s.cycles.use_adaptive_sampling = True
    s.render.threads_mode = "AUTO"
    s.render.resolution_x, s.render.resolution_y = size
    s.render.film_transparent = True
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA"
    s.view_settings.view_transform = "Khronos PBR Neutral"
    s.view_settings.exposure = exposure
    w = bpy.data.worlds.new("sky")
    w.use_nodes = True
    s.world = w
    sky = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    sky.inputs[0].default_value = (0.80, 0.88, 1, 1)
    sky.inputs[1].default_value = 0.55

    t = Vector(camera.target)
    c = bpy.data.cameras.new("camera")
    c.lens = camera.lens
    o = bpy.data.objects.new("camera", c)
    o.location = camera.place()
    o.rotation_euler = (t - o.location).to_track_quat("-Z", "Y").to_euler()
    s.collection.objects.link(o)
    s.camera = o

    k = scale
    lamp(t + Vector((-4 * k, -4.5 * k, 6 * k)), t, 620 * k * k, 3.2 * k, (1, 0.96, 0.9))
    lamp(t + Vector((5.5 * k, -3.5 * k, 2.2 * k)), t, 170 * k * k, 4 * k, (0.82, 0.9, 1))
    lamp(t + Vector((2.5 * k, 5 * k, 5 * k)), t, 420 * k * k, 2.4 * k, (1, 1, 1))
    for one in lamps:
        lamp(*one)


def stone_lamps(camera):
    """what makes the facets of an animal glitter: blue from behind on the left, gold on the right, a glint in the eyes"""
    k = camera.distance / 9.8
    return [
        ((-3.2 * k, 3.2 * k, 3.4 * k), (0, 0, 1.4), 380 * k * k, 1.6, (0.55, 0.75, 1)),
        ((3.8 * k, 1.6 * k, 1.6 * k), (0, 0, 1.2), 420 * k * k, 1.0, (1, 0.78, 0.42)),
        ((-0.6 * k, -6 * k, 4.6 * k), (0, 0, 1.6), 170 * k * k, 0.8, (1, 1, 1)),
    ]


def shoot(path):
    bpy.context.scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def walk_round(paths, size=(500, 625), samples=44):
    """as many views as there are paths. The figure stands still, the camera and the lamps walk round it"""
    s = bpy.context.scene
    centre = group("walk")
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.type in ("LIGHT", "CAMERA"):
            here = o.matrix_world.copy()
            o.parent = centre
            o.matrix_world = here
    s.render.resolution_x, s.render.resolution_y = size
    s.cycles.samples = samples
    s.render.use_persistent_data = True
    for i, path in enumerate(paths):
        centre.rotation_euler = (0, 0, -2 * math.pi * i / len(paths))
        shoot(path)
