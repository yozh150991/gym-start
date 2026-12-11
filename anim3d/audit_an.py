import bpy, sys, math, addon_utils
from mathutils import Vector
addon_utils.enable('cycles')
bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=int(sys.argv[3]); s.cycles.use_denoising=True; s.cycles.transparent_max_bounces=64; s.cycles.max_bounces=max(s.cycles.max_bounces,12); s.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(1,1,1,1); b.inputs[1].default_value=0.4
l=bpy.data.lights.new('k','AREA'); l.energy=110; l.size=2.0; lo=bpy.data.objects.new('k',l); s.collection.objects.link(lo)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); s.collection.objects.link(co); s.camera=co
def look(o,frm,to): o.location=frm; o.rotation_euler=(Vector(to)-Vector(frm)).to_track_quat('-Z','Y').to_euler()
if len(sys.argv)>7 and sys.argv[7]=='noseam':
    for o in bpy.data.objects:
        if o.type=='MESH' and 'seam' in o.data.attributes:
            a=o.data.attributes['seam']; a.data.foreach_set('value',[0.0]*len(a.data))
AZ=[int(a) for a in sys.argv[4].split(',')]; ZS=[float(z) for z in sys.argv[5].split(',')]
R=float(sys.argv[6]) if len(sys.argv)>6 else 2.3
TX=float(sys.argv[8]) if len(sys.argv)>8 else 0.0; TY=float(sys.argv[9]) if len(sys.argv)>9 else -0.07
cam.lens=110; s.render.resolution_x=s.render.resolution_y=460
for az in AZ:
    for zc in ZS:
        a=math.radians(az); la=math.radians(az+38)
        # az 0 = front (camera at -y)
        frm=(TX+R*math.sin(a),TY-R*math.cos(a),zc+0.25*min(R,1.0)); to=(TX,TY,zc)
        look(co,frm,to); look(lo,(3.2*math.sin(la),-0.07-3.2*math.cos(la),zc+2.0),to)
        s.render.filepath='%s/a%03d_z%03d.png'%(sys.argv[2],az,int(zc*100)); bpy.ops.render.render(write_still=True)
