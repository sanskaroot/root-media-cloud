"""Blender 5.2.5 (Cycles CPU) 3-word Animated WebP + MP4 benchmark for Howrah Bridge + Gutkha.

Generates 3 procedural 3D vertical (352x640) 2-second loops matching the Wan 2.2 hero-word test:
  1. howrah_bridge
  2. protective_steel_hood
  3. tobacco_supari

Run via Blender CLI:
  blender --background --factory-startup --python tools/cpu-webp-benchmark/blender_3_hero_webp.py
"""

from __future__ import annotations

import json
import math
import os
import subprocess
import time
from pathlib import Path

import bpy

OUT_DIR = Path(os.environ.get("OUT_DIR", "benchmark-output/blender"))
WIDTH = int(os.environ.get("RENDER_W", "352"))
HEIGHT = int(os.environ.get("RENDER_H", "640"))
FRAMES = int(os.environ.get("RENDER_FRAMES", "16"))
FPS = int(os.environ.get("RENDER_FPS", "8"))
SAMPLES = int(os.environ.get("CYCLES_SAMPLES", "12"))


def reset_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = SAMPLES
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 4
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.render.resolution_x = WIDTH
    scene.render.resolution_y = HEIGHT
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS
    scene.frame_start = 1
    scene.frame_end = FRAMES
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.view_transform = "Standard"

    world = bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.025, 0.04, 0.075, 1.0)
        bg.inputs[1].default_value = 0.8


def make_mat(name: str, color, metallic=0.0, roughness=0.45, emission=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission is not None and emission_strength > 0:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def add_light(kind: str, loc, rot=(0, 0, 0), energy=500.0, color=(1, 1, 1), size=2.0):
    data = bpy.data.lights.new(name=kind, type=kind)
    data.energy = energy
    data.color = color
    if kind == "AREA":
        data.size = size
    obj = bpy.data.objects.new(name=kind, object_data=data)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = rot
    return obj


def add_camera(loc, target=(0, 0, 1.0), lens=42.0):
    cam_data = bpy.data.cameras.new("Camera")
    cam_data.lens = lens
    cam = bpy.data.objects.new("Camera", cam_data)
    bpy.context.collection.objects.link(cam)
    cam.location = loc
    bpy.context.scene.camera = cam

    empty = bpy.data.objects.new("Target", None)
    bpy.context.collection.objects.link(empty)
    empty.location = target
    track = cam.constraints.new(type="TRACK_TO")
    track.target = empty
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"
    return cam, empty


def add_box(name, loc, scale, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    return obj


def build_howrah_bridge():
    reset_scene()
    steel = make_mat("Steel", (0.28, 0.31, 0.36), metallic=0.88, roughness=0.35)
    water = make_mat("Water", (0.04, 0.09, 0.14), metallic=0.25, roughness=0.12)
    glow = make_mat("Glow", (1.0, 0.72, 0.32), metallic=0.0, roughness=0.2, emission=(1.0, 0.68, 0.25), emission_strength=6.0)

    # River surface
    bpy.ops.mesh.primitive_plane_add(size=36, location=(0, 0, 0))
    river = bpy.context.active_object
    river.data.materials.append(water)

    # Bridge deck
    add_box("Deck", (0, 0, 1.35), (14.0, 1.3, 0.18), steel)

    # Two iconic main towers + cantilever arch girders
    for sx in (-3.2, 3.2):
        for sy in (-0.55, 0.55):
            add_box(f"Tower_{sx}_{sy}", (sx, sy, 3.4), (0.32, 0.26, 4.4), steel)
        add_box(f"Cross_{sx}", (sx, 0, 5.2), (0.28, 1.25, 0.24), steel)
        add_box(f"MidCross_{sx}", (sx, 0, 3.4), (0.24, 1.2, 0.18), steel)

    # Suspension hangers + deck lamps
    for x in [-2.6, -1.95, -1.3, -0.65, 0.0, 0.65, 1.3, 1.95, 2.6]:
        h = 2.6 - 0.14 * (x * x)
        for sy in (-0.52, 0.52):
            add_box(f"Hanger_{x}_{sy}", (x, sy, 1.35 + h / 2), (0.055, 0.055, h), steel)
        add_box(f"Lamp_{x}", (x, 0.0, 1.52), (0.09, 0.09, 0.09), glow)

    # Upper curved truss ribs
    for i in range(10):
        t = -2.9 + i * 0.64
        t2 = t + 0.64
        z1 = 3.95 - 0.12 * (t * t)
        z2 = 3.95 - 0.12 * (t2 * t2)
        ang = math.atan2(z2 - z1, t2 - t)
        for sy in (-0.52, 0.52):
            add_box(f"Rib_{i}_{sy}", ((t + t2) / 2, sy, (z1 + z2) / 2), (0.72, 0.12, 0.16), steel, (0, -ang, 0))

    add_light("AREA", (-4.5, -5.0, 6.0), (0.8, 0, -0.7), energy=900, color=(1.0, 0.72, 0.42), size=4.0)
    add_light("AREA", (5.0, 4.5, 5.0), (-0.9, 0, 2.4), energy=700, color=(0.45, 0.70, 1.0), size=5.0)
    cam, _ = add_camera((0.0, -9.8, 2.6), (0.0, 0.0, 2.4), lens=38.0)

    # Smooth push-in camera animation
    cam.location = (-1.6, -10.5, 2.4)
    cam.keyframe_insert(data_path="location", frame=1)
    cam.location = (0.9, -7.8, 2.8)
    cam.keyframe_insert(data_path="location", frame=FRAMES)


def build_protective_steel_hood():
    reset_scene()
    steel_dark = make_mat("SteelDark", (0.20, 0.23, 0.28), metallic=0.92, roughness=0.32)
    steel_bright = make_mat("SteelBright", (0.55, 0.59, 0.65), metallic=0.95, roughness=0.22)
    bolt_mat = make_mat("Bolt", (0.75, 0.62, 0.42), metallic=0.90, roughness=0.28)
    floor_mat = make_mat("Floor", (0.04, 0.045, 0.055), metallic=0.2, roughness=0.5)

    bpy.ops.mesh.primitive_plane_add(size=18, location=(0, 0, 0))
    bpy.context.active_object.data.materials.append(floor_mat)

    # Main vertical bridge hanger column
    add_box("HangerBase", (0, 0, 2.2), (0.9, 0.45, 4.4), steel_dark)

    # Sloped protective steel hood wrapping the joint
    add_box("HoodFront", (0, -0.38, 1.05), (1.35, 0.16, 1.45), steel_bright, (0.22, 0, 0))
    add_box("HoodBack", (0, 0.38, 1.05), (1.35, 0.16, 1.45), steel_bright, (-0.22, 0, 0))
    add_box("HoodTop", (0, 0, 1.82), (1.38, 0.72, 0.18), steel_bright)
    add_box("CrossGirder", (0, 0, 0.42), (3.4, 0.65, 0.68), steel_dark)

    # Brass bolts along hood flange
    for bx in (-0.52, -0.26, 0.0, 0.26, 0.52):
        for bz in (0.75, 1.25):
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.045, depth=0.14, location=(bx, -0.49, bz), rotation=(math.pi / 2, 0, 0))
            bpy.context.active_object.data.materials.append(bolt_mat)

    add_light("AREA", (-3.5, -3.5, 4.5), (0.9, 0, -0.7), energy=800, color=(0.95, 0.86, 0.72), size=3.0)
    add_light("AREA", (3.8, 2.8, 3.2), (-1.1, 0, 2.2), energy=650, color=(0.40, 0.72, 1.0), size=3.2)
    cam, _ = add_camera((-2.6, -4.4, 2.0), (0, 0, 1.25), lens=48.0)

    # Smooth orbit around the steel hood
    for f in (1, FRAMES):
        ang = -0.55 if f == 1 else 0.45
        cam.location = (math.sin(ang) * 4.8, -math.cos(ang) * 4.8, 1.9 + (0.25 if f == FRAMES else 0.0))
        cam.keyframe_insert(data_path="location", frame=f)


def build_tobacco_supari():
    reset_scene()
    pedestal_mat = make_mat("Pedestal", (0.09, 0.10, 0.12), metallic=0.15, roughness=0.45)
    supari_outer = make_mat("SupariOuter", (0.42, 0.22, 0.11), metallic=0.05, roughness=0.65)
    supari_inner = make_mat("SupariInner", (0.76, 0.62, 0.46), metallic=0.0, roughness=0.55)
    leaf_mat = make_mat("Leaf", (0.24, 0.18, 0.10), metallic=0.02, roughness=0.68)

    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=1.6, depth=0.35, location=(0, 0, 0.175))
    bpy.context.active_object.data.materials.append(pedestal_mat)

    parent = bpy.data.objects.new("HeroGroup", None)
    bpy.context.collection.objects.link(parent)
    parent.location = (0, 0, 1.1)

    # Whole stylized areca nut (supari)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=20, radius=0.48, location=(-0.55, 0.0, 0.1))
    nut1 = bpy.context.active_object
    nut1.scale = (1.0, 0.9, 1.25)
    nut1.data.materials.append(supari_outer)
    nut1.parent = parent

    # Halved stylized areca nut showing lighter core
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=20, radius=0.44, location=(0.55, -0.1, 0.25))
    nut2 = bpy.context.active_object
    nut2.scale = (1.0, 0.55, 1.15)
    nut2.rotation_euler = (0.2, -0.35, 0.4)
    nut2.data.materials.append(supari_inner)
    nut2.parent = parent

    # Dried shredded leaf ribbons
    for i in range(6):
        ang = i * (math.pi / 3.0)
        obj = add_box(
            f"LeafRibbon_{i}",
            (math.cos(ang) * 0.72, math.sin(ang) * 0.52, -0.45),
            (0.68, 0.16, 0.05),
            leaf_mat,
            (0.15, 0.1 * (i % 2), ang + 0.5),
        )
        obj.parent = parent

    parent.rotation_euler = (0, 0, 0.0)
    parent.keyframe_insert(data_path="rotation_euler", frame=1)
    parent.rotation_euler = (0, 0, math.pi * 0.65)
    parent.keyframe_insert(data_path="rotation_euler", frame=FRAMES)

    add_light("AREA", (-3.2, -3.5, 4.2), (0.85, 0, -0.7), energy=850, color=(1.0, 0.85, 0.68), size=2.8)
    add_light("AREA", (3.5, 2.5, 2.8), (-1.1, 0, 2.3), energy=500, color=(0.55, 0.75, 1.0), size=3.0)
    add_camera((0.0, -4.6, 2.05), (0, 0, 1.05), lens=50.0)


def render_word(slug: str, word: str, builder) -> dict:
    t0 = time.time()
    builder()
    frames_dir = OUT_DIR / "frames" / slug
    frames_dir.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    scene.render.filepath = str(frames_dir / "frame_")
    bpy.ops.render.render(animation=True)
    t_render = time.time() - t0

    mp4_path = OUT_DIR / f"{slug}.mp4"
    webp_path = OUT_DIR / f"{slug}.webp"

    subprocess.run(
        [
            "ffmpeg", "-y", "-framerate", str(FPS),
            "-i", str(frames_dir / "frame_%04d.png"),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
            str(mp4_path),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-framerate", str(FPS),
            "-i", str(frames_dir / "frame_%04d.png"),
            "-vcodec", "libwebp", "-lossless", "0", "-compression_level", "4",
            "-q:v", "75", "-loop", "0", "-preset", "picture", "-an",
            str(webp_path),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    total_s = time.time() - t0
    return {
        "slug": slug,
        "word": word,
        "render_seconds": round(t_render, 2),
        "total_seconds": round(total_s, 2),
        "mp4_kb": round(mp4_path.stat().st_size / 1024, 1),
        "webp_kb": round(webp_path.stat().st_size / 1024, 1),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    t_all = time.time()
    items = [
        render_word("blender_01_howrah_bridge", "हावड़ा ब्रिज", build_howrah_bridge),
        render_word("blender_02_protective_steel_hood", "protective steel hoods", build_protective_steel_hood),
        render_word("blender_03_tobacco_supari", "तंबाकू / सुपारी", build_tobacco_supari),
    ]
    summary = {
        "engine": "Blender 5.2.5 Cycles CPU",
        "resolution": f"{WIDTH}x{HEIGHT}",
        "frames": FRAMES,
        "fps": FPS,
        "duration_sec": round(FRAMES / FPS, 2),
        "samples": SAMPLES,
        "cost_usd": 0.0,
        "total_seconds": round(time.time() - t_all, 2),
        "avg_seconds_per_clip": round(sum(i["total_seconds"] for i in items) / len(items), 2),
        "items": items,
    }
    (OUT_DIR / "blender_benchmark.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
