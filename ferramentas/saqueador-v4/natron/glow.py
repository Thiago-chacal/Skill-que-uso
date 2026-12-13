# Natron headless: glow (Blur + Merge screen) vertical 1080x1920 sobre still v4
import os
base = os.path.expanduser("~/workspace/saqueador-v4")
read = app.createNode("fr.inria.openfx.ReadOIIO")
read.getParam("filename").setValue(base + "/stills-v4/09-armadilha.png")
blur = app.createNode("net.sf.openfx.BlurPlugin")
blur.connectInput(0, read)
try:
    blur.getParam("size").setValue(18.0)
except Exception as e:
    print("blur size:", e, [p.getScriptName() for p in blur.getParams()])
merge = app.createNode("net.sf.openfx.MergePlugin")
merge.connectInput(0, blur)   # A (glow)
merge.connectInput(1, read)   # B (base)
try:
    merge.getParam("operation").setValue("screen")
except Exception as e:
    print("merge op:", e)
try:
    merge.getParam("mix").setValue(0.35)
except Exception as e:
    print("merge mix:", e, [p.getScriptName() for p in merge.getParams()])
write = app.createNode("fr.inria.openfx.WriteOIIO")
write.connectInput(0, merge)
write.getParam("filename").setValue(base + "/natron/glow-####.png")
app.render(write, 1, 1)
print("RENDER OK")
