#!/usr/bin/env python3
"""Blender 4.0 Cycles generator for photorealistic 3D physics plates (04 & 06) of Y6 Reel.

Hybrid Pipeline ("Blender for 3D physics/metal/glass + Nano for human/organic/molded scenes"):
  - plate_04_spheres.jpg : Raytraced 20mA glowing cyan glass sphere vs 100mA amber crystal sphere
  - plate_06_coil.jpg    : 84-turn toroidal copper CT coil with curved orange & blue PVC wires

Run:
  python3 blender_plates.py
"""
import math
import random
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "assets" / "plates"
TEX_DIR = ROOT / "build" / "blender_tex"

if "--render" not in sys.argv:
    from PIL import Image
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TEX_DIR.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["blender", "--background", "--python-exit-code", "1", "--python", __file__, "--", "--render"],
        check=True,
    )
    mapping = [
        (TEX_DIR / "plate_04_raw.png", OUT_DIR / "plate_04_spheres.jpg"),
        (TEX_DIR / "plate_06_raw.png", OUT_DIR / "plate_06_coil.jpg"),
    ]
    for png_p, jpg_p in mapping:
        Image.open(png_p).convert("RGB").save(jpg_p, "JPEG", quality=92, optimize=True)
        png_p.unlink(missing_ok=True)
        print(f"[BLENDER->JPG] Saved {jpg_p} ({jpg_p.stat().st_size} bytes)")
    sys.exit(0)

import bpy
from mathutils import Vector, Euler


def set_in(node, name, val):
    if name in node.inputs:
        node.inputs[name].default_value = val


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def setup_cycles(samples=72):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.015
    sc.cycles.sample_clamp_direct = 8.0
    sc.cycles.sample_clamp_indirect = 3.0
    try:
        sc.cycles.use_denoising = True
        sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        sc.cycles.use_denoising = False
    sc.cycles.max_bounces = 8
    sc.cycles.diffuse_bounces = 3
    sc.cycles.glossy_bounces = 4
    sc.cycles.transmission_bounces = 8
    sc.cycles.transparent_max_bounces = 6

    sc.render.resolution_x = 720
    sc.render.resolution_y = 1280
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"

    try:
        sc.view_settings.view_transform = "AgX"
        sc.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        sc.view_settings.view_transform = "Filmic"
        sc.view_settings.look = "Medium High Contrast"
    sc.view_settings.exposure = 0.05

    world = bpy.data.worlds.new("StudioWorld")
    sc.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    set_in(bg, "Color", (0.014, 0.018, 0.026, 1.0))
    set_in(bg, "Strength", 0.30)
    return sc


def add_cam(loc, target, lens=48.0, fstop=3.5):
    cam_data = bpy.data.cameras.new("Cam")
    cam_data.lens = lens
    cam_data.sensor_width = 36.0
    cam_obj = bpy.data.objects.new("Cam", cam_data)
    bpy.context.collection.objects.link(cam_obj)
    cam_obj.location = Vector(loc)
    direction = Vector(target) - Vector(loc)
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    cam_data.dof.use_dof = True
    cam_data.dof.focus_distance = direction.length
    cam_data.dof.aperture_fstop = fstop
    bpy.context.scene.camera = cam_obj
    return cam_obj


def add_area_light(name, loc, target, energy, size, color=(1.0, 1.0, 1.0)):
    ld = bpy.data.lights.new(name, type="AREA")
    ld.energy = energy
    ld.size = size
    ld.color = color
    lo = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(lo)
    lo.location = Vector(loc)
    lo.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return lo


def add_point_light(name, loc, energy, radius, color=(1.0, 1.0, 1.0), hide_direct=False):
    ld = bpy.data.lights.new(name, type="POINT")
    ld.energy = energy
    ld.shadow_soft_size = radius
    ld.color = color
    lo = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(lo)
    lo.location = Vector(loc)
    if hide_direct:
        lo.visible_camera = False
        lo.visible_transmission = False
        lo.visible_glossy = False
    return lo


def add_bevel(obj, width=0.015, segments=3):
    mod = obj.modifiers.new("Bevel", "BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.shade_smooth()


def make_procedural_noise_mat(name, base_col, metallic=0.0, rough_min=0.2, rough_max=0.55, bump_dist=0.008, scale=18.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    set_in(bsdf, "Base Color", (*base_col, 1.0))
    set_in(bsdf, "Metallic", metallic)

    tex = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.65
    nt.links.new(tex.outputs["Object"], noise.inputs["Vector"])

    ramp = nt.nodes.new("ShaderNodeMapRange")
    ramp.inputs["To Min"].default_value = rough_min
    ramp.inputs["To Max"].default_value = rough_max
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Value"])
    nt.links.new(ramp.outputs["Result"], bsdf.inputs["Roughness"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.24
    bump.inputs["Distance"].default_value = bump_dist
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def make_crystal_glass_mat(name, tint_rgb, abs_rgb, abs_density=0.95):
    """Pure refractive crystal glass with internal volume absorption (no milky surface emission)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    set_in(bsdf, "Base Color", (*tint_rgb, 1.0))
    set_in(bsdf, "Roughness", 0.02)
    set_in(bsdf, "IOR", 1.54)
    set_in(bsdf, "Transmission Weight", 0.97)
    set_in(bsdf, "Coat Weight", 0.85)
    vol = nt.nodes.new("ShaderNodeVolumeAbsorption")
    vol.inputs["Color"].default_value = (*abs_rgb, 1.0)
    vol.inputs["Density"].default_value = abs_density
    nt.links.new(vol.outputs["Volume"], nt.nodes["Material Output"].inputs["Volume"])
    return mat


def add_soft_inner_core(name, loc, radius, glow_rgb, strength=6.5):
    """Soft edge-faded glowing inner sphere (no hard circle edge) visible inside crystal shell."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=radius, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    bpy.ops.object.shade_smooth()
    obj.visible_shadow = False

    mat = bpy.data.materials.new(name + "_Mat")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    trans = nt.nodes.new("ShaderNodeBsdfTransparent")
    emit = nt.nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = (*glow_rgb, 1.0)
    emit.inputs["Strength"].default_value = strength

    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.45
    inv = nt.nodes.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0
    nt.links.new(lw.outputs["Facing"], inv.inputs[1])
    pw = nt.nodes.new("ShaderNodeMath")
    pw.operation = "POWER"
    pw.inputs[1].default_value = 2.6
    nt.links.new(inv.outputs["Value"], pw.inputs[0])

    nt.links.new(pw.outputs["Value"], mix.inputs["Fac"])
    nt.links.new(trans.outputs["BSDF"], mix.inputs[1])
    nt.links.new(emit.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    obj.data.materials.append(mat)
    return obj


# ---------------------------------------------------------------------------
# SCENE 4: 20mA Small Cyan Glass Sphere vs 100mA Giant Amber Crystal Sphere
# ---------------------------------------------------------------------------
def render_plate_04_spheres():
    clear_scene()
    sc = setup_cycles(samples=72)

    bpy.ops.mesh.primitive_plane_add(size=20.0, location=(0, 0, 0))
    floor = bpy.context.active_object
    floor.data.materials.append(
        make_procedural_noise_mat("DarkWetSlate", (0.032, 0.038, 0.048), metallic=0.14, rough_min=0.12, rough_max=0.40, bump_dist=0.012, scale=8.0)
    )

    bpy.ops.mesh.primitive_plane_add(size=22.0, location=(0, 6.2, 4.0), rotation=(math.radians(82), 0, 0))
    wall = bpy.context.active_object
    wall.data.materials.append(
        make_procedural_noise_mat("SlateWall", (0.016, 0.024, 0.036), metallic=0.0, rough_min=0.65, rough_max=0.88, bump_dist=0.01, scale=5.0)
    )

    # Small cyan sphere (20 mA) - lower left clearly inside frame
    r_small = 0.27
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r_small, location=(-0.62, -1.35, r_small))
    s_small = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    s_small.data.materials.append(make_crystal_glass_mat("CyanMarble", (0.55, 0.92, 1.0), (0.12, 0.72, 1.0), abs_density=1.8))
    add_soft_inner_core("CyanCoreGlow", (-0.62, -1.35, r_small), r_small * 0.58, (0.10, 0.78, 1.0), strength=5.0)
    add_point_light("CyanFloorGlow", (-0.62, -1.35, r_small), energy=12.0, radius=0.15, color=(0.12, 0.78, 1.0), hide_direct=True)

    # Giant amber sphere (100 mA) - middle right
    r_big = 1.38
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=r_big, location=(0.48, 0.55, r_big))
    s_big = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    s_big.data.materials.append(make_crystal_glass_mat("AmberOrb", (0.98, 0.52, 0.08), (0.92, 0.28, 0.02), abs_density=1.05))
    add_soft_inner_core("AmberCoreGlow", (0.48, 0.55, r_big), r_big * 0.45, (1.0, 0.42, 0.04), strength=4.2)
    add_point_light("AmberFloorGlow", (0.48, 0.55, r_big), energy=110.0, radius=0.5, color=(1.0, 0.48, 0.08), hide_direct=True)

    add_area_light("KeyTop", (-1.9, -2.8, 4.6), (0.2, 0.2, 1.0), energy=260.0, size=2.4, color=(1.0, 0.94, 0.85))
    add_area_light("RimLeft", (-3.5, 0.4, 1.6), (-0.5, -0.8, 0.5), energy=155.0, size=2.2, color=(0.42, 0.76, 1.0))
    add_area_light("RimBack", (2.8, 2.4, 2.5), (0.4, 0.5, 1.2), energy=220.0, size=2.6, color=(1.0, 0.62, 0.22))

    add_cam(loc=(-0.02, -5.15, 1.28), target=(0.02, 0.10, 1.02), lens=44.0, fstop=3.4)

    png = TEX_DIR / "plate_04_raw.png"
    sc.render.filepath = str(png)
    bpy.ops.render.render(write_still=True)


# ---------------------------------------------------------------------------
# SCENE 6: Toroidal Copper CT Coil (84 radial windings) + Orange & Blue Wires
# ---------------------------------------------------------------------------
def add_smooth_wire(name, x_off, y_front, y_bore, mat):
    """Smooth 3D PVC cable clearing top/bottom copper torus in front (-0.45) and passing cleanly through bore (+0.05)."""
    curve = bpy.data.curves.new(name, type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.105
    curve.bevel_resolution = 8
    sp = curve.splines.new("BEZIER")
    pts = [
        (x_off, y_front, 3.2),
        (x_off, y_front, 1.15),
        (x_off, y_front + 0.04, 0.82),
        (x_off, y_bore, 0.34),
        (x_off, y_bore, -0.34),
        (x_off, y_front + 0.04, -0.82),
        (x_off, y_front, -1.15),
        (x_off, y_front, -3.2),
    ]
    sp.bezier_points.add(len(pts) - 1)
    for i, co in enumerate(pts):
        bp = sp.bezier_points[i]
        bp.co = Vector(co)
        bp.handle_left_type = "AUTO"
        bp.handle_right_type = "AUTO"
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def render_plate_06_coil():
    clear_scene()
    sc = setup_cycles(samples=72)

    bpy.ops.mesh.primitive_plane_add(size=10.0, location=(0, 0.65, 0), rotation=(math.radians(90), 0, 0))
    bpy.context.active_object.data.materials.append(
        make_procedural_noise_mat("AnodizedSlate", (0.065, 0.072, 0.082), metallic=0.35, rough_min=0.45, rough_max=0.72, bump_dist=0.008, scale=28.0)
    )

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0.42, 0))
    br = bpy.context.active_object
    br.scale = (1.36, 0.14, 2.65)
    bpy.ops.object.transform_apply(scale=True)
    add_bevel(br, 0.03, 3)
    mat_steel = make_procedural_noise_mat("BrushedSteel", (0.28, 0.30, 0.33), metallic=0.92, rough_min=0.24, rough_max=0.44, bump_dist=0.006, scale=45.0)
    br.data.materials.append(mat_steel)

    # Inner dark core ring
    R_maj = 0.84
    bpy.ops.mesh.primitive_torus_add(major_segments=64, minor_segments=24, major_radius=R_maj, minor_radius=0.21, location=(0, 0.02, 0), rotation=(math.radians(90), 0, 0))
    core = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    core.data.materials.append(make_procedural_noise_mat("CoreSteel", (0.14, 0.14, 0.15), metallic=0.75, rough_min=0.35, rough_max=0.55, bump_dist=0.005, scale=30.0))

    # 84 Copper windings aligned perpendicularly around the torus tangent!
    mat_copper = make_procedural_noise_mat("EnamelledCopper", (0.86, 0.40, 0.14), metallic=1.0, rough_min=0.14, rough_max=0.24, bump_dist=0.002, scale=65.0)
    rng = random.Random(42)
    num_turns = 84
    for k in range(num_turns):
        ang = (2.0 * math.pi * k) / num_turns
        cx = R_maj * math.cos(ang)
        cz = R_maj * math.sin(ang)
        tangent = Vector((-math.sin(ang), 0.0, math.cos(ang)))
        bpy.ops.mesh.primitive_torus_add(
            major_segments=28, minor_segments=12,
            major_radius=0.258, minor_radius=0.032,
            location=(cx, 0.02, cz),
        )
        turn = bpy.context.active_object
        eul = tangent.to_track_quat("Z", "Y").to_euler()
        turn.rotation_euler = Euler((eul.x + rng.uniform(-0.015, 0.015), eul.y, eul.z), "XYZ")
        bpy.ops.object.shade_smooth()
        turn.data.materials.append(mat_copper)

    # Smooth clear amber Kapton tape binding collar around bottom section of coil
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.294, depth=0.36, location=(0, 0.02, -0.84), rotation=(0, math.radians(90), 0))
    tape = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    mat_tape = bpy.data.materials.new("KaptonTape")
    mat_tape.use_nodes = True
    bsdf_t = mat_tape.node_tree.nodes["Principled BSDF"]
    set_in(bsdf_t, "Base Color", (0.85, 0.48, 0.12, 1.0))
    set_in(bsdf_t, "Roughness", 0.14)
    set_in(bsdf_t, "Transmission Weight", 0.78)
    set_in(bsdf_t, "IOR", 1.48)
    tape.data.materials.append(mat_tape)

    # Richer saturated Orange & Blue PVC wires clearing front of coil (-0.45) and passing inside bore (+0.04)!
    mat_org = make_procedural_noise_mat("OrangePVC", (0.84, 0.25, 0.02), metallic=0.0, rough_min=0.20, rough_max=0.34, bump_dist=0.004, scale=35.0)
    mat_blu = make_procedural_noise_mat("BluePVC", (0.02, 0.34, 0.85), metallic=0.0, rough_min=0.20, rough_max=0.34, bump_dist=0.004, scale=35.0)
    add_smooth_wire("WireOrange", x_off=-0.185, y_front=-0.46, y_bore=0.04, mat=mat_org)
    add_smooth_wire("WireBlue", x_off=0.175, y_front=-0.46, y_bore=0.04, mat=mat_blu)

    for px in (-0.34, 0.34):
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.028, depth=0.32, location=(px, 0.08, -1.24))
        bpy.context.active_object.data.materials.append(mat_steel)

    add_area_light("KeyLeft", (-2.2, -2.8, 2.0), (0, 0, 0), energy=260.0, size=1.8, color=(1.0, 0.94, 0.86))
    add_area_light("RimRight", (2.6, -1.8, -0.5), (0, 0, 0), energy=155.0, size=1.6, color=(0.58, 0.82, 1.0))
    add_area_light("TopRim", (0.0, -1.2, 3.2), (0, 0, 0), energy=120.0, size=2.2, color=(1.0, 0.98, 0.95))

    add_cam(loc=(0.0, -3.95, 0.0), target=(0.0, 0.02, 0.0), lens=54.0, fstop=4.0)

    png = TEX_DIR / "plate_06_raw.png"
    sc.render.filepath = str(png)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("[BLENDER] Rendering plate_04_spheres.jpg ...")
    render_plate_04_spheres()
    print("[BLENDER] Rendering plate_06_coil.jpg ...")
    render_plate_06_coil()
    print("[BLENDER] Done rendering Blender physics plates 04 & 06!")
