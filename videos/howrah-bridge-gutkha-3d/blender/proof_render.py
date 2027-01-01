import bpy, math, os, json
from mathutils import Vector

OUT = os.environ.get("PROOF_OUT", "proof-output")
os.makedirs(OUT, exist_ok=True)
W, H, FPS, SECONDS = 540, 960, 24, 3
FRAMES = FPS * SECONDS
FONT_PATH = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"

def mat(name, color, metallic=0.0, roughness=0.45):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=(*color,1)
    bs.inputs["Metallic"].default_value=metallic
    bs.inputs["Roughness"].default_value=roughness
    return m

STEEL=mat("weathered structural steel",(0.12,0.19,0.24),0.82,0.32)
DARK=mat("deep steel",(0.035,0.055,0.075),0.7,0.38)
RUST=mat("localized hood corrosion",(0.42,0.13,0.045),0.25,0.7)
FIBRE=mat("washable fibreglass cover",(0.62,0.72,0.75),0.18,0.38)
WATER=mat("Hooghly water",(0.015,0.12,0.19),0.35,0.22)
GOLD=mat("warm brass accent",(0.95,0.48,0.12),0.55,0.28)
TISSUE=mat("medical tissue",(0.55,0.18,0.24),0.05,0.55)
FIBROSIS=mat("fibrotic tissue",(0.83,0.62,0.48),0.0,0.62)
WHITE=mat("clean typography",(0.92,0.96,1.0),0.0,0.4)
BG=mat("background",(0.012,0.025,0.045),0.05,0.65)

def clear_scene():
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.meshes,bpy.data.curves,bpy.data.cameras,bpy.data.lights):
        pass

def cube(name, loc, scale, material, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object; o.name=name
    o.dimensions=scale; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new("machined edge","BEVEL"); mod.width=bevel; mod.segments=3
        o.modifiers.new("weighted normals","WEIGHTED_NORMAL")
    return o

def cyl(name, loc, radius, depth, material, vertices=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    o=bpy.context.object; o.name=name; o.data.materials.append(material); return o

def sphere(name, loc, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material); return o

def beam(name,a,b,width,material):
    mid=(Vector(a)+Vector(b))/2; d=Vector(b)-Vector(a)
    o=cube(name,mid,(width,width,d.length),material,width*0.12)
    o.rotation_mode="QUATERNION"; o.rotation_quaternion=d.to_track_quat("Z","Y")
    return o

def text_obj(body, loc, size, material=WHITE, name="caption"):
    cu=bpy.data.curves.new(name,"FONT"); cu.body=body; cu.size=size; cu.align_x="CENTER"
    if os.path.exists(FONT_PATH):
        try: cu.font=bpy.data.fonts.load(FONT_PATH)
        except: pass
    ob=bpy.data.objects.new(name,cu); bpy.context.collection.objects.link(ob); ob.location=loc
    ob.data.materials.append(material); return ob

def camera_setup(loc, target):
    bpy.ops.object.camera_add(location=loc); cam=bpy.context.object; cam.name="animated proof camera"
    cam.rotation_euler=(Vector(target)-cam.location).to_track_quat("-Z","Y").to_euler()
    bpy.context.scene.camera=cam; cam.data.lens=42
    return cam

def lighting():
    bpy.ops.object.light_add(type="AREA", location=(1,-4,7)); key=bpy.context.object
    key.data.energy=1500; key.data.shape="DISK"; key.data.size=7
    key.rotation_euler=(Vector((0,0,0))-key.location).to_track_quat("-Z","Y").to_euler()
    bpy.ops.object.light_add(type="AREA", location=(-5,2,3)); fill=bpy.context.object
    fill.data.energy=900; fill.data.color=(0.35,0.58,1.0); fill.data.size=5
    fill.rotation_euler=(Vector((0,0,0))-fill.location).to_track_quat("-Z","Y").to_euler()

def base_scene(name):
    clear_scene(); sc=bpy.context.scene; sc.render.engine="BLENDER_EEVEE_NEXT"
    sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100
    sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=FRAMES
    sc.world.color=(0.025,0.035,0.055)
    sc.view_settings.view_transform="AgX"
    sc.render.image_settings.file_format="FFMPEG"
    sc.render.ffmpeg.format="MPEG4"; sc.render.ffmpeg.codec="H264"
    sc.render.ffmpeg.constant_rate_factor="MEDIUM"; sc.render.ffmpeg.ffmpeg_preset="GOOD"
    sc.render.filepath=os.path.join(OUT,name+".mp4")
    return sc

def animate_camera(cam, start, end):
    cam.location=start; cam.keyframe_insert(data_path="location",frame=1)
    cam.location=end; cam.keyframe_insert(data_path="location",frame=FRAMES)
    for fc in cam.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation="BEZIER"

def bridge():
    sc=base_scene("proof_01_bridge")
    cube("river plane",(0,0,-1.7),(22,16,0.2),WATER)
    # Twin bridge towers and trussed deck: intentionally a cinematic reconstruction.
    for x in (-2.0,2.0):
        cube("tower leg",(x,0,1.2),(0.24,0.24,6),STEEL)
        cube("tower crosshead",(x,0,4.15),(0.28,0.28,0.5),DARK)
    cube("deck",(0,0,0.15),(12,0.65,0.28),DARK)
    for i in range(13):
        x=-5.7+i*0.95
        beam("side truss diagonal",(x,-0.4,0.25),(x+0.48,-0.4,1.55),0.11,STEEL)
        beam("side truss diagonal",(x+0.48,-0.4,1.55),(x+0.95,-0.4,0.25),0.11,STEEL)
        beam("side truss top",(x,-0.4,1.55),(x+0.95,-0.4,1.55),0.1,STEEL)
    for x in (-1.1,-0.55,0,0.55,1.1):
        beam("hanger",(x,0,0.25),(x,0,3.1),0.07,GOLD)
    for x in (-5,-3,3,5):
        cyl("river pier",(x,0,-0.7),0.42,2.0,STEEL)
    # Animated cloud-like mist bands.
    for i in range(5):
        ob=sphere("river mist",(i*2-4,1.4,-1.1),(1.5,0.12,0.18),mat("mist "+str(i),(0.15,0.28,0.35)))
        ob.keyframe_insert(data_path="location",frame=1); ob.location.x+=1.4
        ob.keyframe_insert(data_path="location",frame=FRAMES)
    text_obj("हावड़ा ब्रिज",(0,-1.0,4.8),0.65)
    cam=camera_setup((8,-14,7),(0,0,0.8)); animate_camera(cam,(8,-14,7),(5,-10,5.4))
    lighting()

def engineering():
    sc=base_scene("proof_02_engineering")
    # A real 3D hanger rod, lower joint, removable hood and local corrosion.
    cube("structural beam",(0,0,2.8),(5.2,0.65,0.5),STEEL,0.08)
    cyl("hanger rod",(0,0,1.1),0.16,3.2,GOLD)
    cyl("joint collar",(0,0,-0.35),0.42,0.35,DARK)
    hood=cube("protective steel hood",(0,-0.08,-0.82),(1.45,1.0,0.7),RUST,0.18)
    # Cover seam and bolts.
    for x in (-0.5,0.5):
        for y in (-0.48,0.32):
            cyl("hood bolt",(x,y,-0.82),0.07,0.12,GOLD,16)
    beam("secondary hanger",(1.6,0,2.4),(1.6,0,-0.1),0.09,STEEL)
    label=text_obj("नुकसान: protective hood",(0,-1.0,-1.7),0.35)
    cam=camera_setup((4,-8,2.4),(0,0,0.5)); animate_camera(cam,(4,-8,2.4),(2.4,-5.2,0.7))
    hood.rotation_euler[2]=0; hood.keyframe_insert(data_path="rotation_euler",frame=1)
    hood.rotation_euler[2]=math.radians(9); hood.keyframe_insert(data_path="rotation_euler",frame=FRAMES)
    lighting()

def medical():
    sc=base_scene("proof_03_medical")
    # Layered, non-graphic oral tissue/fibrosis educational model.
    for z,scale,material,n in [
        (-0.55,(2.7,0.38,0.35),TISSUE,"mucosal layer"),
        (0.0,(2.45,0.3,0.3),FIBROSIS,"fibrotic tissue layer"),
        (0.52,(2.7,0.38,0.35),TISSUE,"upper tissue layer")]:
        sphere(n,(0,0,z),scale,material)
    for i in range(7):
        x=-1.8+i*0.6
        beam("fibrous band",(x,-0.05,-0.22),(x+0.22,-0.05,0.22),0.045,WHITE)
    text_obj("ऊतक में सख्ती",(0,-0.7,1.2),0.42)
    text_obj("शैक्षिक 3D दृश्य",(0,-0.7,-1.45),0.26)
    cam=camera_setup((5,-8,3),(0,0,0)); animate_camera(cam,(5,-8,3),(3.2,-5.5,1.2))
    # Subtle tissue pulse/rotation to ensure actual scene motion.
    for ob in [o for o in sc.objects if o.type=="MESH" and ("layer" in o.name or "band" in o.name)]:
        ob.scale=ob.scale*0.96; ob.keyframe_insert(data_path="scale",frame=1)
        ob.scale=ob.scale/0.96*1.04; ob.keyframe_insert(data_path="scale",frame=FRAMES)
    lighting()

def typography():
    sc=base_scene("proof_04_hindi_typography")
    cube("dark stage",(0,0,-1.8),(12,8,0.2),BG)
    title=text_obj("गुटखा छोड़िए",(0,0,0.1),0.95,GOLD,"Hindi kinetic title")
    sub=text_obj("सार्वजनिक जगह पर मत थूकिए",(0,-0.4,-1.1),0.34,WHITE,"Hindi supporting line")
    title.location.x=-1.8; title.keyframe_insert(data_path="location",frame=1)
    title.location.x=0; title.keyframe_insert(data_path="location",frame=18)
    title.location.x=0.25; title.keyframe_insert(data_path="location",frame=FRAMES)
    sub.scale=(0.8,0.8,0.8); sub.keyframe_insert(data_path="scale",frame=1)
    sub.scale=(1,1,1); sub.keyframe_insert(data_path="scale",frame=FRAMES)
    cam=camera_setup((0,-10,1.0),(0,0,0)); animate_camera(cam,(0,-10,1.0),(0,-8.5,0.5))
    lighting()

def render_one(name, build):
    build(); sc=bpy.context.scene
    sc.frame_set(1); sc.render.filepath=os.path.join(OUT,name+".mp4")
    bpy.ops.render.render(animation=True)
    return {"file":name+".mp4","frames":FRAMES,"fps":FPS,"width":W,"height":H}

results=[]
for name,fn in [("proof_01_bridge",bridge),("proof_02_engineering",engineering),("proof_03_medical",medical),("proof_04_hindi_typography",typography)]:
    results.append(render_one(name,fn))
with open(os.path.join(OUT,"proof_manifest.json"),"w") as f:
    json.dump({"renderer":"Blender","version":bpy.app.version_string,"style":"Balanced + Hybrid","outputs":results},f,ensure_ascii=False,indent=2)
print("HOWRAH_PROOF_RENDER_COMPLETE "+json.dumps(results))
