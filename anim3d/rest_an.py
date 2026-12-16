import bpy, sys, addon_utils
from mathutils import Vector
addon_utils.enable('cycles')
bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=int(sys.argv[3]); s.cycles.use_denoising=True; s.cycles.transparent_max_bounces=64; s.cycles.max_bounces=max(s.cycles.max_bounces,12); s.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(1,1,1,1); b.inputs[1].default_value=0.4
l=bpy.data.lights.new('k','AREA'); l.energy=110; l.size=2.0; lo=bpy.data.objects.new('k',l); s.collection.objects.link(lo)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); s.collection.objects.link(co); s.camera=co
def look(o,frm,to): o.location=frm; o.rotation_euler=(Vector(to)-Vector(frm)).to_track_quat('-Z','Y').to_euler()
views={'clav':((0.25,-1.7,1.62),(0.03,-0.10,1.385),230,(640,440)),'nape2':((0.5,1.7,1.75),(0.0,0.05,1.40),150,(520,440)),'handL':((0.9,-0.9,0.95),(0.27,-0.13,0.76),150,(480,480)),'kneeF':((-0.5,-1.6,0.6),(0.0,-0.08,0.42),110,(480,480)),'footF':((-0.7,-1.3,0.45),(0.0,-0.12,0.06),110,(480,480)),'armL':((1.5,-1.0,1.25),(0.22,-0.08,1.08),110,(480,560)),'nape':((0.9,1.5,1.52),(0,-0.04,1.43),120,(520,560)),'neckF':((-0.5,-1.6,1.5),(0,-0.1,1.42),120,(520,560)),'faceF':((0.0,-1.2,1.57),(0,-0.12,1.545),120,(520,560)),'headB':((0.5,1.1,1.62),(0,-0.06,1.54),120,(520,560)),'face':((-0.35,-1.1,1.56),(0,-0.12,1.53),110,(520,520)),'faceS':((-1.1,-0.25,1.55),(0,-0.10,1.53),110,(520,520)),'short':((-0.9,-1.9,1.0),(0,-0.1,0.83),80,(520,520)),'shortB':((0.9,1.8,1.0),(0,-0.08,0.83),80,(520,520)),'front':((-1.0,-3.6,1.2),(0,-0.08,0.85),55,(420,760)),'back':((1.0,3.5,1.2),(0,-0.08,0.85),55,(420,760)),'torsoF':((-0.7,-2.0,1.35),(0,-0.1,1.2),80,(520,560)),'torsoB':((0.7,1.9,1.35),(0,-0.05,1.2),80,(520,560))}
for name in sys.argv[4].split(','):
    frm,to,lens,res=views[name]; cam.lens=lens; s.render.resolution_x,s.render.resolution_y=res
    look(co,frm,to); look(lo,(frm[0]*1.5-(1.5 if frm[1]<0 else -1.5),frm[1]*0.8,3.0),(0,0,1.1))
    s.render.filepath=sys.argv[2]+'/an_'+name+'.png'; bpy.ops.render.render(write_still=True)
