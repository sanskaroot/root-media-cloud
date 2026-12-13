import bpy, math, os, subprocess
from mathutils import Vector
OUT=os.environ.get("BLENDER_OUTPUT","block01.mp4")
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def mat(name,color,metallic=0.0,rough=0.45):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
 p=m.node_tree.nodes.get("Principled BSDF"); p.inputs["Base Color"].default_value=(*color,1); p.inputs["Metallic"].default_value=metallic; p.inputs["Roughness"].default_value=rough
 return m
stone=mat("Warm architectural stone",(0.32,0.37,0.31),0.12,0.32); dark=mat("Forest green glazing",(0.018,0.065,0.048),0.32,0.22); gold=mat("Muted brushed brass",(0.62,0.39,0.12),0.72,0.25); ground=mat("Dark landscaped ground",(0.025,0.043,0.034),0,0.85); glass=mat("Deep atrium glass",(0.012,0.035,0.04),0.45,0.12)
def cube(name,loc,scale,material,bevel=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(material)
 if bevel:
  m=o.modifiers.new("Soft machined edges","BEVEL"); m.width=bevel; m.segments=3; o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
 return o
cube("Ground",(0,0,-0.55),(180,180,1),ground); cube("Arrival axis",(0,-20,-0.015),(10,55,0.12),stone,0.08)
for x in (-5.4,5.4): cube("Brass inlay",(x,-20,0.06),(0.09,55,0.035),gold,0.01)
cube("West wing",(-18,7,7),(22,30,14),stone,0.5); cube("East wing",(18,7,7),(22,30,14),stone,0.5); cube("Central headquarters",(0,8,13),(18,34,26),stone,0.55)
cube("Recessed glass atrium",(0,-9,13),(11,0.22,18),glass,0.04); cube("Entrance canopy",(0,-11.2,4.3),(15,5,0.65),dark,0.16); cube("Gold fascia",(0,-13.75,4.35),(15,0.12,0.14),gold,0.025)
for x in range(-8,9,2): cube("Atrium mullion",(x,-9.17,13),(0.10,0.12,17),gold,0.025)
for z in (5,9,13,17,21): cube("Atrium band",(0,-9.2,z),(11,0.12,0.10),gold,0.02)
for wx in (-18,18):
 for z in (3,6,9,12): cube("Wing glazing",(wx,-8,z),(15,0.18,1.25),dark,0.04)
 for y in (-5,2,9,16,23): cube("Wing pier",(wx,y,7),(0.5,0.5,14),gold,0.035)
bpy.ops.mesh.primitive_torus_add(major_radius=3,minor_radius=0.13,major_segments=96,minor_segments=12,location=(0,-9.55,24)); bpy.context.object.name="Abstract radial architectural halo"; bpy.context.object.data.materials.append(gold)
for i in range(24):
 a=2*math.pi*i/24; p1=Vector((3.05*math.cos(a),-9.58,24+3.05*math.sin(a))); p2=Vector((4*math.cos(a),-9.58,24+4*math.sin(a))); d=p2-p1
 bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=0.045,depth=d.length,location=(p1+p2)/2); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.data.materials.append(gold)
for x in (-29,-24,24,29):
 for y in (-7,2,11,20):
  bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=0.45,depth=4,location=(x,y,2)); bpy.context.object.data.materials.append(stone)
  bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=2.6,location=(x,y,5)); o=bpy.context.object; o.scale=(1,0.8,1.3); o.data.materials.append(dark)
def aim(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(0,-42,4.5)); cam=bpy.context.object; cam.name="Cinematic crane reveal"; bpy.context.scene.camera=cam; cam.data.lens=38
for f,loc,target,lens in [(1,(0,-42,4.5),(0,4,11),38),(95,(0,-32,10),(0,5,12),40),(190,(3,-20,22),(0,7,12),42),(300,(7,-8,30),(0,8,11),45)]:
 cam.location=loc; aim(cam,target); cam.data.lens=lens; cam.keyframe_insert(data_path="location",frame=f); cam.keyframe_insert(data_path="rotation_euler",frame=f); cam.data.keyframe_insert(data_path="lens",frame=f)
# Blender 4.3 and earlier exposed Action.fcurves directly. Blender 4.4+/5.x
# stores curves in layered Actions; traverse the active Action Slot's channel bags.
action=cam.animation_data.action
curves=[]
if hasattr(action, "fcurves"):
 curves=list(action.fcurves)
else:
 slot=getattr(cam.animation_data, "action_slot", None)
 for layer in action.layers:
  for strip in layer.strips:
   bag=None
   try:
    bag=strip.channelbag(slot) if slot is not None else None
   except (TypeError, RuntimeError):
    bag=None
   if bag is not None:
    curves.extend(list(bag.fcurves))
if not curves:
 raise RuntimeError("Camera animation curves were not found in the active Blender Action")
for fc in curves:
 for kp in fc.keyframe_points: kp.interpolation='BEZIER'
def area(name,loc,power,color,size,target):
 bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.name=name; l.data.energy=power; l.data.color=color; l.data.shape='DISK'; l.data.size=size; aim(l,target)
area("Warm dawn key",(-28,-25,38),5200,(1,0.73,0.43),24,(0,5,8)); area("Cool sky fill",(22,-4,28),3000,(0.47,0.65,0.72),22,(0,6,12)); area("Gold rim",(0,30,32),4200,(1,0.56,0.22),18,(0,8,12))
world=bpy.context.scene.world or bpy.data.worlds.new("Dawn atmosphere"); bpy.context.scene.world=world; world.use_nodes=True; world.node_tree.nodes["Background"].inputs[0].default_value=(0.012,0.025,0.022,1); world.node_tree.nodes["Background"].inputs[1].default_value=0.35
scene=bpy.context.scene
engine_items=scene.render.bl_rna.properties['engine'].enum_items
available_engines={item.identifier for item in engine_items}
print('BLENDER_VERSION:', bpy.app.version_string)
print('AVAILABLE_RENDER_ENGINES:', sorted(available_engines))
if 'BLENDER_EEVEE_NEXT' in available_engines:
 scene.render.engine='BLENDER_EEVEE_NEXT'
elif 'BLENDER_EEVEE' in available_engines:
 scene.render.engine='BLENDER_EEVEE'
else:
 raise RuntimeError('No supported Eevee render engine is available; refusing an unapproved renderer fallback')
print('SELECTED_RENDER_ENGINE:', scene.render.engine)
eevee_settings=getattr(scene,'eevee',None)
if eevee_settings is not None and hasattr(eevee_settings,'taa_render_samples'):
 eevee_settings.taa_render_samples=16
 print('EEVEE_RENDER_SAMPLES: 16')
else:
 print('EEVEE_RENDER_SAMPLES: renderer default (sample property unavailable in this Blender build)')
scene.render.resolution_x=640; scene.render.resolution_y=360; scene.render.resolution_percentage=100; scene.render.fps=24; scene.frame_start=1; scene.frame_end=240
# Benchmark uses the identical scene and render settings, but renders only 20 frames.
# Production remains a separate, explicitly selected workflow mode.
benchmark_only=os.environ.get("BLENDER_BENCHMARK_ONLY") == "1"
variant=os.environ.get("BLENDER_VARIANT","A").upper()
if variant not in ("A","B"):
 raise RuntimeError("BLENDER_VARIANT must be A or B")
if benchmark_only:
 scene.frame_end=20
print("RENDER_FRAME_TARGET:", scene.frame_end)
print("RENDER_RESOLUTION:", scene.render.resolution_x, "x", scene.render.resolution_y)
print("RENDER_FPS:", scene.render.fps)
print("RENDER_THREADS_MODE:", getattr(scene.render, "threads_mode", "build-default"))
# Emit a durable, exact frame counter to the Actions log after every completed frame.
_progress={"last":0}
def _frame_progress(scene, _depsgraph=None):
 current=int(scene.frame_current)
 if current != _progress["last"]:
  _progress["last"]=current
  total=int(scene.frame_end-scene.frame_start+1)
  pct=100.0*current/total
  print(f"FRAME_PROGRESS: {current}/{total} ({pct:.1f}%)", flush=True)
if _frame_progress not in bpy.app.handlers.render_post:
 bpy.app.handlers.render_post.append(_frame_progress)
# Blender 5.0 gates video formats behind ImageFormatSettings.media_type.
# Switch media_type BEFORE assigning file_format, then verify every enum.
image_settings=scene.render.image_settings
if hasattr(image_settings, "media_type"):
 media_type_ids={item.identifier for item in image_settings.bl_rna.properties["media_type"].enum_items}
 print("IMAGE_MEDIA_TYPES:", sorted(media_type_ids))
 if "VIDEO" not in media_type_ids:
  raise RuntimeError("Blender build does not expose VIDEO media_type")
 image_settings.media_type="VIDEO"
file_format_ids={item.identifier for item in image_settings.bl_rna.properties["file_format"].enum_items}
print("VIDEO_FILE_FORMATS:", sorted(file_format_ids))
if "FFMPEG" not in file_format_ids:
 raise RuntimeError("Blender build does not expose FFMPEG after selecting VIDEO media_type")
image_settings.file_format="FFMPEG"
ffmpeg=scene.render.ffmpeg
for prop, wanted in (("format","MPEG4"),("codec","H264"),("constant_rate_factor","HIGH"),("ffmpeg_preset","GOOD"),("audio_codec","NONE")):
 ids={item.identifier for item in ffmpeg.bl_rna.properties[prop].enum_items}
 print("FFMPEG_ENUM_"+prop.upper()+":", sorted(ids))
 if wanted not in ids:
  raise RuntimeError("Unsupported FFmpeg setting "+prop+"="+wanted+"; available="+repr(sorted(ids)))
 setattr(ffmpeg,prop,wanted)
image_settings.color_mode="RGB"
scene.render.filepath=os.path.abspath(OUT)
scene.view_settings.view_transform='AgX'; scene.view_settings.look='AgX - Medium High Contrast'; scene.camera.data.dof.use_dof=True; scene.camera.data.dof.aperture_fstop=8

bpy.ops.object.empty_add(type='PLAIN_AXES',location=(0,6,12)); focus=bpy.context.object; scene.camera.data.dof.focus_object=focus
# Camera-facing Hindi kinetic typography, pinned to camera for legibility through the crane reveal.
scene.camera.data.dof.use_dof=False
font_path=os.environ.get('DEVANAGARI_FONT','')
if not font_path:
 try:
  font_path=subprocess.check_output(['fc-match','-f','%{file}','Noto Sans Devanagari'],text=True).strip()
 except Exception:
  font_path=''
if not font_path or not os.path.isfile(font_path):
 raise RuntimeError('Noto Sans Devanagari font not found; refusing to render broken Hindi glyphs')
dev_font=bpy.data.fonts.load(font_path)
def camera_text(name, body, size, color, local_y, start_frame, end_frame):
 curve=bpy.data.curves.new(name,'FONT'); curve.body=body; curve.font=dev_font; curve.size=size
 curve.extrude=0.001; curve.align_x='LEFT'
 obj=bpy.data.objects.new(name,curve); scene.collection.objects.link(obj)
 obj.parent=scene.camera; obj.location=(-3.25,local_y,-8.0); obj.rotation_euler=(0,0,0)
 material=bpy.data.materials.new(name+' emissive'); material.diffuse_color=(*color,1); material.use_nodes=True
 nodes=material.node_tree.nodes; nodes.clear()
 out=nodes.new('ShaderNodeOutputMaterial'); emission=nodes.new('ShaderNodeEmission')
 emission.inputs['Color'].default_value=(*color,1); emission.inputs['Strength'].default_value=0.0
 material.node_tree.links.new(emission.outputs[0],out.inputs['Surface']); obj.data.materials.append(material)
 obj.location.y=local_y-0.28; obj.keyframe_insert(data_path='location',frame=start_frame)
 obj.location.y=local_y; obj.keyframe_insert(data_path='location',frame=start_frame+18)
 obj.scale=(0.94,0.94,0.94); obj.keyframe_insert(data_path='scale',frame=start_frame)
 obj.scale=(1,1,1); obj.keyframe_insert(data_path='scale',frame=start_frame+18)
 strength=emission.inputs['Strength']
 for frame,value in ((start_frame,0.0),(start_frame+18,2.4),(end_frame-18,2.4),(end_frame,0.0)):
  strength.default_value=value; strength.keyframe_insert(data_path='default_value',frame=frame)
 return obj
camera_text('Hindi main title','एक नया अध्याय',0.68,(1.0,0.72,0.30),-2.35,18,250)
camera_text('Hindi supporting title','शौर्य भवन',0.42,(0.78,0.88,0.66),-2.92,34,235)
if variant == "A":
 scene.frame_set(1)
 if os.environ.get("BLENDER_PREFLIGHT_ONLY") == "1":
  scene.frame_end=2
  print("PREFLIGHT_MODE: rendering 2-frame H.264 silent MP4 smoke test")
 else:
  print("VARIANT A: full Blender animation, 240 frames at 640x360/24fps")
 bpy.ops.render.render(animation=True)
else:
 # B uses one authored Blender still; all camera travel is created later by FFmpeg.
 scene.frame_set(120)
 if hasattr(scene.render.image_settings,"media_type"):
  scene.render.image_settings.media_type="IMAGE"
 scene.render.image_settings.file_format="PNG"
 scene.render.filepath=os.path.abspath(OUT if OUT.lower().endswith(".png") else "block01-still.png")
 print("VARIANT B: rendering one Blender still at frame 120; FFmpeg will create 10s zoom/pan")
 bpy.ops.render.render(write_still=True)

# Run trigger: EGL runtime dependency is registered in the Block 01 workflow.
