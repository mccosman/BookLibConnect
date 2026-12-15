"""Fern poly scene builder for Blender (bpy). Builds a Fern-lit shot around a rigged poly character.

Run headless:
  blender -b -P fern_poly_scene.py -- --char hero.glb --hair-color 0.35,0.18,0.08 \
      --world teal --frames 216 --res 1920x1080 --samples 32 --out /path/shot_

--char        .glb/.gltf/.fbx character (e.g. Mixamo-rigged, Meshy/Tripo image-to-3D). Omit for a placeholder figure.
--hair-color  RGB 0-1 for any material/mesh whose name contains "hair" (Fern: hair is always colored).
--world       teal | amber | red | blue | purple  (sets the cool fill / fog color; the practical stays warm except red)
--move        push | orbit | glide
--frames      24 fps; 216 = 9 s
--still       render one frame only (fast look-test)
Skin rule: every non-hair, non-cloth material on the character becomes matte chalk-white porcelain.
Name cloth materials with "cloth"/"shirt"/"coat"/"jacket"/"pants" to keep their color.
"""
import bpy, sys, math, argparse

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--char", default="")
ap.add_argument("--hair-color", default="0.35,0.18,0.08")
ap.add_argument("--world", default="teal")
ap.add_argument("--move", default="push")
ap.add_argument("--frames", type=int, default=216)
ap.add_argument("--res", default="1920x1080")
ap.add_argument("--samples", type=int, default=32)
ap.add_argument("--still", action="store_true")
ap.add_argument("--denoise", action="store_true")
ap.add_argument("--out", default="//fern_shot_")
a = ap.parse_args(argv)

WORLDS = {  # cool fill / fog color, practical (key) color
    "teal":   ((0.10, 0.55, 0.60), (1.0, 0.55, 0.22)),
    "amber":  ((0.55, 0.35, 0.15), (1.0, 0.60, 0.25)),
    "red":    ((0.60, 0.04, 0.03), (1.0, 0.08, 0.05)),
    "blue":   ((0.08, 0.18, 0.65), (1.0, 0.55, 0.22)),
    "purple": ((0.40, 0.12, 0.60), (1.0, 0.50, 0.30)),
}
cool, warm = WORLDS[a.world]
hair_rgb = tuple(float(x) for x in a.hair_color.split(","))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
w, h = (int(x) for x in a.res.split("x"))
sc.render.resolution_x, sc.render.resolution_y = w, h
sc.render.fps = 24
sc.frame_start, sc.frame_end = 1, (1 if a.still else a.frames)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = a.samples
# The blender.org build has OpenImageDenoise; Ubuntu's apt build does not. Pass --denoise only on the former.
sc.cycles.use_denoising = a.denoise
sc.view_settings.view_transform = "AgX" if "AgX" in [v.identifier for v in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
sc.view_settings.look = "None"


def mat(name, rgb, rough=0.6, emit=0.0, sss=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    if sss and "Subsurface Weight" in b.inputs:
        b.inputs["Subsurface Weight"].default_value = sss
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


PORCELAIN = mat("porcelain_skin", (0.92, 0.92, 0.90), rough=0.55, sss=0.08)
HAIR = mat("fern_hair", hair_rgb, rough=0.45)
FLOOR = mat("set_floor", (0.08, 0.08, 0.09), rough=0.35)
WALL = mat("set_wall", (0.12, 0.12, 0.13), rough=0.8)

# --- set: floor + back wall (Fern keeps sets simple, dark, slightly glossy) ---
bpy.ops.mesh.primitive_plane_add(size=30)
bpy.context.object.data.materials.append(FLOOR)
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 6, 0), rotation=(math.radians(90), 0, 0))
bpy.context.object.data.materials.append(WALL)

# --- character ---
CLOTH_KEYS = ("cloth", "shirt", "coat", "jacket", "pants", "trouser", "cloak", "dress", "shoe", "boot", "tie", "suit")
if a.char:
    ext = a.char.lower().rsplit(".", 1)[-1]
    if ext in ("glb", "gltf"):
        bpy.ops.import_scene.gltf(filepath=a.char)
    elif ext == "fbx":
        bpy.ops.import_scene.fbx(filepath=a.char)
    else:
        raise SystemExit("--char must be .glb/.gltf/.fbx")
    for ob in [o for o in sc.objects if o.type == "MESH" and o.data.materials]:
        for i, m in enumerate(ob.data.materials):
            n = ((m.name if m else "") + " " + ob.name).lower()
            if "hair" in n or "brow" in n:
                ob.data.materials[i] = HAIR
            elif not any(k in n for k in CLOTH_KEYS):
                ob.data.materials[i] = PORCELAIN
    meshes = [o for o in sc.objects if o.type == "MESH" and o.dimensions.z > 0.3 and o.name not in ("Plane", "Plane.001")]
    top = max((o.matrix_world.translation.z + o.dimensions.z / 2 for o in meshes), default=1.8)
else:
    # placeholder poly figure (stand-in until a real model is supplied)
    coat = mat("coat_cloth", (0.06, 0.07, 0.09), rough=0.7)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.22, depth=0.75, location=(0, 0, 1.15))
    bpy.ops.object.shade_smooth()
    bpy.context.object.data.materials.append(coat)
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.14, depth=0.8, location=(0, 0, 0.4))
    bpy.context.object.data.materials.append(coat)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.13, location=(0, 0, 1.68))
    bpy.ops.object.shade_smooth()
    bpy.context.object.data.materials.append(PORCELAIN)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.135, location=(0, 0.025, 1.73))
    bpy.context.object.scale = (1.0, 1.0, 0.75)
    bpy.context.object.data.materials.append(HAIR)
    top = 1.85

# --- Fern lighting: warm practical key, cool fill, strong rim from behind ---
def light(kind, loc, energy, rgb, size=0.5, rot=(0, 0, 0)):
    bpy.ops.object.light_add(type=kind, location=loc, rotation=rot)
    L = bpy.context.object.data
    L.energy, L.color = energy, rgb
    if kind == "AREA":
        L.size = size
    if kind == "SPOT":
        L.spot_size, L.spot_blend = math.radians(45), 0.6
    return bpy.context.object

light("POINT", (-0.9, 0.5, top + 0.15), 450, warm)                                  # practical lamp, in frame behind-left
light("AREA", (2.5, -2.0, 2.5), 45, cool, size=3, rot=(math.radians(60), 0, math.radians(50)))   # cool fill
rim = light("SPOT", (0.7, 1.6, top + 0.4), 1400, cool if a.world != "red" else warm,
            rot=(math.radians(-115), 0, math.radians(15)))                          # rim from behind
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=(-0.9, 0.5, top + 0.15))  # visible practical bulb (bloom source)
bpy.context.object.data.materials.append(mat("bulb", warm, emit=25))

# --- haze: volumetric world fog in the cool color ---
world = bpy.data.worlds.new("fern_world"); sc.world = world; world.use_nodes = True
nt = world.node_tree
nt.nodes["Background"].inputs["Color"].default_value = (*[c * 0.05 for c in cool], 1)
vol = nt.nodes.new("ShaderNodeVolumePrincipled")
vol.inputs["Color"].default_value = (*cool, 1)
vol.inputs["Density"].default_value = 0.012
nt.links.new(vol.outputs[0], nt.nodes["World Output"].inputs["Volume"])

# --- camera: low angle, shallow focus, slow move ---
bpy.ops.object.empty_add(location=(0, 0, top - 0.25))
target = bpy.context.object
bpy.ops.object.camera_add(location=(0.9, -3.4, top - 0.7))
cam = bpy.context.object; sc.camera = cam
cam.data.lens = 35
cam.data.dof.use_dof = True
cam.data.dof.focus_object = target
cam.data.dof.aperture_fstop = 1.8
c = cam.constraints.new("TRACK_TO"); c.target = target; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
end = sc.frame_end
if a.move == "push":
    cam.location = (0.9, -3.6, top - 0.7); cam.keyframe_insert("location", frame=1)
    cam.location = (0.6, -2.4, top - 0.6); cam.keyframe_insert("location", frame=end)
elif a.move == "orbit":
    cam.location = (1.8, -3.0, top - 0.6); cam.keyframe_insert("location", frame=1)
    cam.location = (-1.2, -3.2, top - 0.6); cam.keyframe_insert("location", frame=end)
else:  # glide: low and rising slightly
    cam.location = (0.4, -3.8, 0.5); cam.keyframe_insert("location", frame=1)
    cam.location = (0.4, -2.8, 0.8); cam.keyframe_insert("location", frame=end)

sc.render.filepath = a.out
if a.still:
    sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(write_still=True)
else:
    sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(animation=True)
print("FERN_SCENE_DONE", a.out)
