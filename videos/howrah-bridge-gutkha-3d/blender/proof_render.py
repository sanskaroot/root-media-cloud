import bpy
import json
import math
import os
import time
from mathutils import Vector

OUT = os.environ.get("PROOF_OUT", "proof-output")
PNG_DIR = os.path.join(OUT, "png")
os.makedirs(PNG_DIR, exist_ok=True)

W = int(os.environ.get("PROOF_W", "540"))
H = int(os.environ.get("PROOF_H", "960"))
SAMPLES = int(os.environ.get("CYCLES_SAMPLES", "8"))
THREADS = int(os.environ.get("CYCLES_THREADS", "4"))


def mat(name, color, metallic=0.0, roughness=0.45):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    if not m.use_nodes:
        m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    if bs:
        bs.inputs["Base Color"].default_value = (*color, 1)
        bs.inputs["Metallic"].default_value = metallic
        bs.inputs["Roughness"].default_value = roughness
    return m


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def cube(name, loc, scale, material, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    if bevel:
        mod = o.modifiers.new("machined edge", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    return o


def cyl(name, loc, radius, depth, material, vertices=28):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=vertices, radius=radius, depth=depth, location=loc
    )
    o = bpy.context.object
    o.name = name
    o.data.materials.append(material)
    return o


def sphere(name, loc, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=14, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    o.data.materials.append(material)
    return o


def beam(name, a, b, width, material):
    mid = (Vector(a) + Vector(b)) / 2
    d = Vector(b) - Vector(a)
    o = cube(name, mid, (width, width, d.length), material, width * 0.1)
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = d.to_track_quat("Z", "Y")
    return o


def make_camera(name, loc, target, lens=42):
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=target)
    tgt = bpy.context.object
    tgt.name = f"{name}_target"

    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    cam.name = name
    cam.data.lens = lens

    c = cam.constraints.new(type="TRACK_TO")
    c.target = tgt
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    return cam


def lighting():
    bpy.ops.object.light_add(type="AREA", location=(2, -5, 8))
    key = bpy.context.object
    key.data.energy = 1800
    key.data.shape = "DISK"
    key.data.size = 7
    key.rotation_euler = (Vector((0, 0, 0.5)) - key.location).to_track_quat("-Z", "Y").to_euler()

    bpy.ops.object.light_add(type="AREA", location=(-6, 3, 4))
    fill = bpy.context.object
    fill.data.energy = 1000
    fill.data.color = (0.42, 0.65, 1.0)
    fill.data.size = 6
    fill.rotation_euler = (Vector((0, 0, 0.5)) - fill.location).to_track_quat("-Z", "Y").to_euler()

    bpy.ops.object.light_add(type="SUN", location=(5, -3, 10))
    sun = bpy.context.object
    sun.data.energy = 2.0
    sun.data.color = (1.0, 0.88, 0.72)


def configure_cycles(bg_color=(0.025, 0.04, 0.07)):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = False
    sc.cycles.max_bounces = 4
    sc.cycles.diffuse_bounces = 2
    sc.cycles.glossy_bounces = 2
    sc.render.threads_mode = "FIXED"
    sc.render.threads = THREADS

    sc.render.resolution_x = W
    sc.render.resolution_y = H
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.view_settings.view_transform = "Standard"

    world = sc.world or bpy.data.worlds.new("World")
    sc.world = world
    world.color = bg_color
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (*bg_color, 1.0)
        bg.inputs[1].default_value = 0.85
    return sc


def render_angles(scene_id, angles):
    sc = bpy.context.scene
    rendered = []
    for angle_id, loc, target, lens in angles:
        cam = make_camera(f"{scene_id}_{angle_id}", loc, target, lens=lens)
        sc.camera = cam
        rel_path = os.path.join("png", f"{scene_id}_{angle_id}.png")
        abs_path = os.path.join(OUT, rel_path)
        sc.render.filepath = abs_path

        t0 = time.monotonic()
        bpy.ops.render.render(write_still=True)
        elapsed = round(time.monotonic() - t0, 3)

        rendered.append({
            "scene": scene_id,
            "angle": angle_id,
            "file": rel_path,
            "width": W,
            "height": H,
            "render_seconds": elapsed,
        })
        print(f"RENDERED {rel_path} in {elapsed}s", flush=True)
    return rendered


def scene_bridge():
    clear_scene()
    configure_cycles((0.03, 0.055, 0.095))
    steel = mat("weathered_steel", (0.20, 0.28, 0.34), 0.78, 0.36)
    dark = mat("deep_steel", (0.06, 0.09, 0.12), 0.72, 0.40)
    water = mat("hooghly_water", (0.02, 0.15, 0.24), 0.28, 0.20)
    gold = mat("warm_accent", (0.95, 0.56, 0.18), 0.45, 0.30)

    cube("river_plane", (0, 0, -1.7), (26, 18, 0.2), water)
    for x in (-2.0, 2.0):
        cube("tower_leg", (x, 0, 1.2), (0.26, 0.26, 6.0), steel)
        cube("tower_crosshead", (x, 0, 4.15), (0.34, 0.34, 0.5), dark)
    cube("deck", (0, 0, 0.15), (12.5, 0.85, 0.30), dark)
    for i in range(13):
        x = -5.7 + i * 0.95
        beam("truss_diag_a", (x, -0.42, 0.25), (x + 0.48, -0.42, 1.6), 0.11, steel)
        beam("truss_diag_b", (x + 0.48, -0.42, 1.6), (x + 0.95, -0.42, 0.25), 0.11, steel)
        beam("truss_top", (x, -0.42, 1.6), (x + 0.95, -0.42, 1.6), 0.10, steel)
    for x in (-1.1, -0.55, 0, 0.55, 1.1):
        beam("hanger", (x, 0, 0.25), (x, 0, 3.15), 0.08, gold)
    for x in (-5.0, -3.0, 3.0, 5.0):
        cyl("river_pier", (x, 0, -0.7), 0.42, 2.0, steel)
    lighting()

    # 3 distinct camera angles from one reusable Blender scene
    return render_angles("bridge", [
        ("01_wide", (9.5, -14.5, 6.8), (0.0, 0.0, 0.9), 36),
        ("02_deck", (4.5, -7.2, 2.1), (0.0, 0.0, 0.8), 44),
        ("03_hanger", (1.8, -4.6, 1.9), (0.0, 0.0, 1.3), 50),
    ])


def scene_engineering():
    clear_scene()
    configure_cycles((0.025, 0.035, 0.055))
    steel = mat("structural_steel", (0.24, 0.32, 0.38), 0.80, 0.34)
    dark = mat("joint_dark", (0.07, 0.09, 0.12), 0.72, 0.38)
    rust = mat("hood_corrosion", (0.52, 0.16, 0.06), 0.22, 0.72)
    gold = mat("hanger_highlight", (0.95, 0.56, 0.18), 0.50, 0.28)
    fibre = mat("fibreglass_panel", (0.64, 0.76, 0.80), 0.16, 0.38)

    cube("structural_beam", (0, 0, 2.8), (5.6, 0.70, 0.52), steel, 0.06)
    cyl("hanger_rod", (0, 0, 1.1), 0.18, 3.2, gold)
    cyl("joint_collar", (0, 0, -0.35), 0.44, 0.36, dark)
    cube("protective_steel_hood", (0, -0.08, -0.82), (1.50, 1.05, 0.72), rust, 0.14)
    cube("fibreglass_reference", (1.95, 0, -0.82), (0.95, 0.85, 0.65), fibre, 0.10)
    for x in (-0.52, 0.52):
        for y in (-0.50, 0.34):
            cyl("hood_bolt", (x, y, -0.82), 0.07, 0.14, gold, 16)
    beam("secondary_hanger", (1.95, 0, 2.55), (1.95, 0, -0.45), 0.10, steel)
    lighting()

    return render_angles("engineering", [
        ("01_assembly", (4.8, -8.0, 2.5), (0.3, 0.0, 0.4), 40),
        ("02_hood_macro", (2.0, -4.4, 0.4), (0.0, 0.0, -0.6), 48),
        ("03_compare_side", (-3.2, -5.8, 1.6), (0.7, 0.0, -0.2), 42),
    ])


def scene_medical():
    clear_scene()
    configure_cycles((0.03, 0.035, 0.06))
    tissue = mat("oral_mucosa", (0.64, 0.22, 0.28), 0.04, 0.52)
    fibrosis = mat("fibrotic_layer", (0.86, 0.66, 0.52), 0.0, 0.62)
    band = mat("fibrous_band", (0.92, 0.94, 0.96), 0.0, 0.42)

    sphere("lower_mucosal_layer", (0, 0, -0.58), (2.7, 0.42, 0.36), tissue)
    sphere("fibrotic_middle_layer", (0, 0, 0.0), (2.48, 0.34, 0.30), fibrosis)
    sphere("upper_mucosal_layer", (0, 0, 0.56), (2.7, 0.42, 0.36), tissue)
    for i in range(7):
        x = -1.8 + i * 0.6
        beam("fibrous_band", (x, -0.06, -0.25), (x + 0.24, -0.06, 0.25), 0.05, band)
    lighting()

    return render_angles("medical", [
        ("01_layers", (4.4, -7.8, 2.6), (0.0, 0.0, 0.0), 42),
        ("02_closeup", (1.6, -5.0, 0.8), (0.0, 0.0, 0.0), 50),
    ])


def scene_backdrop():
    clear_scene()
    configure_cycles((0.015, 0.025, 0.048))
    steel = mat("subtle_steel", (0.10, 0.16, 0.22), 0.75, 0.45)
    gold = mat("accent_bar", (0.90, 0.48, 0.14), 0.45, 0.32)
    cube("dark_stage", (0, 0, -1.8), (12, 8, 0.2), steel)
    cube("accent_strip", (0, 1.5, -1.62), (7.5, 0.14, 0.06), gold)
    lighting()

    return render_angles("typography_bg", [
        ("01_stage", (0.0, -9.0, 1.1), (0.0, 0.0, -0.3), 40),
    ])


t_start = time.monotonic()
outputs = []
outputs.extend(scene_bridge())
outputs.extend(scene_engineering())
outputs.extend(scene_medical())
outputs.extend(scene_backdrop())
total_blender_s = round(time.monotonic() - t_start, 3)

manifest = {
    "renderer": "Blender",
    "version": bpy.app.version_string,
    "engine": "CYCLES_CPU",
    "samples": SAMPLES,
    "threads": THREADS,
    "resolution": [W, H],
    "style": "Balanced + Hybrid (multi-angle PNG -> FFmpeg)",
    "total_pngs": len(outputs),
    "total_blender_seconds": total_blender_s,
    "avg_seconds_per_png": round(total_blender_s / max(1, len(outputs)), 3),
    "outputs": outputs,
}
with open(os.path.join(OUT, "proof_manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

print("HOWRAH_PROOF_PNG_COMPLETE " + json.dumps(manifest, ensure_ascii=False), flush=True)
