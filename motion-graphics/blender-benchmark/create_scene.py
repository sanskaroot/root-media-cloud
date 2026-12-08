import bpy, math, os
from mathutils import Vector

OUT = os.environ.get("BLENDER_OUTPUT_DIR", "out")
os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def mat(name, color, rough=0.82):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*color, 1)
    bs.inputs["Roughness"].default_value = rough
    return m

gold = mat("Lion golden ochre", (0.82, 0.39, 0.09))
mane = mat("Lion warm mane", (0.43, 0.16, 0.045))
cream = mat("Warm cream", (0.96, 0.78, 0.52))
brown = mat("Deep brown", (0.12, 0.055, 0.025))
white = mat("Rabbit ivory", (0.92, 0.88, 0.76))
pink = mat("Rabbit ear rose", (0.85, 0.34, 0.34))
green = mat("Forest green", (0.10, 0.32, 0.15))
leaf = mat("Canopy green", (0.18, 0.46, 0.21))
wood = mat("Tree trunk", (0.22, 0.105, 0.045))
stone = mat("Well stone", (0.42, 0.43, 0.39))
water = mat("Well water", (0.06, 0.28, 0.42), 0.28)

def uv(name, loc, scale, material, parent=None, seg=20, rings=12):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    if parent: o.parent=parent
    return o

def cyl(name, loc, radius, depth, material, parent=None, vertices=12):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    o=bpy.context.object; o.name=name; o.data.materials.append(material)
    if parent: o.parent=parent
    return o

def cone(name, loc, r1, r2, depth, material):
    bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=r1, radius2=r2, depth=depth, location=loc)
    o=bpy.context.object; o.name=name; o.data.materials.append(material)
    return o

# Forest floor
bpy.ops.mesh.primitive_plane_add(size=200, location=(0,0,0))
floor=bpy.context.object; floor.name="Forest clearing"; floor.data.materials.append(green)

# Distant low-poly trees
for x,y,h in [(-7,3,4),(-5,5,5),(6,4,4.5),(8,2,5),(-9,-1,3.5),(9,-2,4)]:
    cyl("Tree trunk",(x,y,h*.35),.28,h*.7,wood)
    uv("Tree canopy",(x,y,h*.83),(1.15,1.0,1.35),leaf,seg=12,rings=8)

# Simple stone well at rear-right
cyl("Well base",(3.7,1.0,.45),1.05,.9,stone,vertices=16)
cyl("Well opening",(3.7,1.0,.93),.77,.08,brown,vertices=16)
cyl("Well water",(3.7,1.0,.98),.68,.035,water,vertices=16)
for x in (3.0,4.4):
    cyl("Well post",(x,1.0,1.8),.09,1.75,wood)
cyl("Well crossbeam",(3.7,1.0,2.65),.1,1.65,wood)
cyl("Well roof",(3.7,1.0,2.95),.95,.12,mane,vertices=4)

# Character roots
bpy.ops.object.empty_add(type="PLAIN_AXES", location=(-2.4,-1.0,0))
lion=bpy.context.object; lion.name="Lion character root"
uv("Lion body",(0,0,1.25),(.92,.52,.72),gold,lion)
uv("Lion mane",(0,-.04,2.05),(.88,.48,.92),mane,lion)
uv("Lion face",(0,-.43,2.05),(.58,.24,.58),gold,lion)
uv("Lion muzzle",(-.02,-.65,1.85),(.36,.16,.23),cream,lion)
uv("Lion nose",(0,-.81,1.98),(.12,.08,.09),brown,lion)
for x in (-.23,.23):
    uv("Lion eye",(x,-.65,2.19),(.075,.055,.095),brown,lion,12,8)
    uv("Lion ear",(x*2.7,-.05,2.72),(.19,.16,.23),gold,lion)
for x in (-.52,.52):
    for y in (-.18,.24):
        uv("Lion paw",(x,y,.42),(.25,.29,.22),gold,lion)
# Tail as a curved-looking chain of spheres
for i in range(5):
    uv("Lion tail segment",(1.0+i*.17,.05,1.4+i*.10),(.13,.13,.13),gold,lion)
uv("Lion tail tuft",(1.85,.05,1.92),(.22,.18,.24),mane,lion)

bpy.ops.object.empty_add(type="PLAIN_AXES", location=(1.1,-1.5,0))
rabbit=bpy.context.object; rabbit.name="Rabbit character root"
uv("Rabbit body",(0,0,1.0),(.58,.43,.7),white,rabbit)
uv("Rabbit head",(0,-.06,1.88),(.48,.4,.48),white,rabbit)
uv("Rabbit muzzle",(0,-.42,1.72),(.25,.14,.18),cream,rabbit)
uv("Rabbit nose",(0,-.55,1.79),(.075,.06,.07),pink,rabbit)
for x in (-.19,.19):
    uv("Rabbit eye",(x,-.42,1.98),(.055,.045,.075),brown,rabbit,12,8)
for x,ang in [(-.22,-.13),(.22,.13)]:
    ear=uv("Rabbit ear",(x,-.04,2.55),(.15,.13,.52),white,rabbit)
    ear.rotation_euler[1]=ang
    inner=uv("Rabbit inner ear",(x,-.16,2.56),(.075,.035,.38),pink,rabbit)
    inner.rotation_euler[1]=ang
for x in (-.34,.34):
    uv("Rabbit foot",(x,.02,.38),(.22,.3,.18),white,rabbit)
uv("Rabbit tail",(.42,.22,1.0),(.2,.2,.2),white,rabbit)

# Small ground flowers
for x in [-4.2,-3.6,0.1,2.3,5.1]:
    for y in [-2.5,0.6]:
        uv("Flower",(x,y,.12),(.09,.09,.09),cream,seg=10,rings=6)

# Lighting and camera
world=bpy.context.scene.world or bpy.data.worlds.new("Forest sky")
bpy.context.scene.world=world
world.color=(0.22,0.22,0.22)
world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.22,0.31,0.42,1)
world.node_tree.nodes["Background"].inputs[1].default_value=.55
bpy.ops.object.light_add(type="AREA", location=(-4,-6,10))
key=bpy.context.object; key.name="Soft forest key"; key.data.energy=1500; key.data.shape="DISK"; key.data.size=8
bpy.ops.object.camera_add(location=(0,-15,7))
cam=bpy.context.object; cam.name="Animated story camera"
target=Vector((0,0,1.5))
cam.rotation_euler=(target-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.type="ORTHO"; cam.data.ortho_scale=13.5
scene=bpy.context.scene; scene.camera=cam

# Character acting: friendly greeting, rabbit's short hop, subtle lion nod
for frame,z in [(1,0),(48,0),(66,.38),(82,0),(130,0),(170,.25),(190,0),(240,0)]:
    rabbit.location.z=z
    rabbit.keyframe_insert(data_path="location",frame=frame)
for frame,rot in [(1,0),(55,.06),(105,-.05),(160,.04),(205,0),(240,0)]:
    lion.rotation_euler[2]=rot
    lion.keyframe_insert(data_path="rotation_euler",frame=frame)
for frame,loc,scale in [(1,(0,-15,7),13.5),(120,(-.5,-14.2,6.5),12.8),(240,(.25,-13.6,6.0),12.0)]:
    cam.location=loc; cam.keyframe_insert(data_path="location",frame=frame)
    cam.data.ortho_scale=scale; cam.data.keyframe_insert(data_path="ortho_scale",frame=frame)

scene.frame_start=1; scene.frame_end=240; scene.render.fps=24
scene.render.resolution_x=1280; scene.render.resolution_y=720; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.render.film_transparent=False
scene.render.engine="CYCLES"
scene.cycles.device="CPU"; scene.cycles.samples=8
scene.cycles.use_denoising=False
scene.render.threads_mode="FIXED"; scene.render.threads=4
scene.view_settings.view_transform="Standard"
scene.render.filepath=os.path.join(OUT,"frames","frame_")
scene.camera.data.lens=50
scene.render.image_settings.color_mode="RGB"
# Save editable source and render the full 10-second animation.
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"blender-lion-rabbit-benchmark.blend"))
bpy.ops.render.render(animation=True)
print("BLENDER_BENCHMARK_RENDER_COMPLETE")
