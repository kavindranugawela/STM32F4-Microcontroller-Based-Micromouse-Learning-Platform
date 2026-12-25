"""Build the fabrication panel from the saved upper-row masters in KiCad 10."""
from pathlib import Path
import json
import pcbnew as p

base = Path(__file__).resolve().parent
target = base / "Fabrication"
target.mkdir(exist_ok=True)
name = "Sensor-Panel"
source = p.LoadBoard(str(base / "Sensor-Breakouts.kicad_pcb"))
b = p.BOARD()
m = p.ToMM
def v(point):
    return p.VECTOR2I(*(round(a*1e6) for a in point))

def line(a,c,layer=p.Edge_Cuts):
    if v(a)==v(c):
        return
    item=p.PCB_SHAPE(b)
    item.SetShape(p.SHAPE_T_SEGMENT)
    item.SetLayer(layer)
    item.SetStart(v(a))
    item.SetEnd(v(c))
    item.SetWidth(50000 if layer==p.Edge_Cuts else 120000)
    b.Add(item)

def text(label,x,y):
    d=p.PCB_TEXT(b)
    d.SetLayer(p.User_1)
    d.SetText(label)
    d.SetPosition(v((x,y)))
    d.SetTextSize(v((.8,.8)))
    d.SetTextThickness(110000)
    b.Add(d)

def net(n):
    if not b.FindNet(n):
        b.Add(p.NETINFO_ITEM(b,n))
    return b.FindNet(n)

def arc(a,mid,c):
    item=p.PCB_SHAPE(b)
    item.SetShape(p.SHAPE_T_ARC)
    item.SetLayer(p.Edge_Cuts)
    item.SetArcGeometry(v(a),v(mid),v(c))
    item.SetWidth(50000)
    b.Add(item)

def tooling(lib,part,ref,x,y):
    import sys
    folder=Path(sys.executable).resolve().parents[1]/'share'/'kicad'/'footprints'
    f=p.FootprintLoad(str(folder/(lib+'.pretty')),part)
    f.SetFPID(p.LIB_ID(lib,part))
    f.SetReference(ref)
    f.SetValue(part)
    f.SetAttributes(f.GetAttributes()|p.FP_BOARD_ONLY|p.FP_EXCLUDE_FROM_BOM|p.FP_EXCLUDE_FROM_POS_FILES)
    for field in f.GetFields():
        field.SetVisible(False)
    f.SetPosition(v((x,y)))
    b.Add(f)

def frame(X,Y,cols,rows):
    end=X+24.9*cols
    bottom=Y+10+rows*18.7+(rows-1)*5
    tab_rows=[]
    # Score off the two 5 mm side rails. Outer tab recesses run into
    # the rails to allow the router to clear the score at the shoulders.
    left,right=X-5,end+5
    for y in (Y,bottom):
        line((left,y),(right,y))
    for x in (left,right):
        line((x,Y),(x,bottom))
    for j in range(cols+1):
        xx=X+j*24.9
        line((xx,Y),(xx,bottom),p.User_1)
        text("V-CUT",xx,Y-2)
    # Keep tooling clear of the right-angle header bodies.
    for j,(xx,yy) in enumerate([(X-2.5,Y+2.5),(end+2.5,Y+2.5),(X-2.5,bottom-2.5),(end+2.5,bottom-2.5)]):
        tooling('MountingHole','MountingHole_2mm',f'H{j+1}',xx,yy)
        if j<3:
            tooling('Fiducial','Fiducial_1mm_Mask2mm',f'FID{j+1}',xx,Y+14 if j<2 else bottom-10)
    for row in range(rows):
        tip=Y+5+row*23.7
        tabs=[X+24.9*j+(11.8 if (row+j)%2==0 else 13.1) for j in range(cols)]
        tab_rows.append(tabs)
        shoulder=tip+4.2
        for h in (tip,shoulder+14.5):
            line((left,h),(right,h),p.User_1)
            text('V-CUT',left-3,h)
        # Mill through the score and into the waste strip for cutter access.
        start=X-1.2
        line((start,tip-1),(start,shoulder))
        for j,tab in enumerate(tabs):
            a,c=tab-10.4,tab+10.4
            line((start,tip-1),(a,tip-1))
            line((a,tip-1),(a,shoulder-.2))
            arc((a,shoulder-.2),(a+.2,shoulder),(a-.2,shoulder))
            line((start+(.2 if j else 0),shoulder),(a-.2,shoulder))
            line((c,tip-1),(c,shoulder-.2))
            arc((c,shoulder-.2),(c-.2,shoulder),(c+.2,shoulder))
            start=c
            if j: text('CNC',a-1.4,tip+1.7)
        line((start,tip-1),(end+1.2,tip-1))
        line((start+.2,shoulder),(end+1.2,shoulder))
        line((end+1.2,tip-1),(end+1.2,shoulder))
    return tab_rows

X,Y=95,50
for row,tabs in enumerate(frame(X,Y,3,4)):
    y=Y+5+row*23.7

    for col,tab in enumerate(tabs):
        sheet=["Front right","Front left"][(row+col)%2]
        srcx=[111.9,138.1][(row+col)%2]
        delta=v((tab-srcx,y+4.2-69.5))
        prefix=f"/Unit{row*3+col+1:02d}/"
        def mapped(n):
            return net(prefix+n.split("/")[-1]) if n else b.FindNet(0)
        fps=[o for o in source.GetFootprints() if o.GetSheetname()==sheet]
        if len(fps)!=29:
            raise ValueError("Unexpected sensor part count")
        for o in fps:
            f=p.Cast_to_FOOTPRINT(o.Duplicate(False))
            f.SetPath(p.KIID_PATH())
            f.SetReference(o.GetReference()+f"_{row*3+col+1:02d}")
            f.Reference().SetVisible(False)
            f.Move(delta)
            b.Add(f)
            pads={q.GetNumber():q.GetNetname() for q in o.Pads()}
            for q in f.Pads():
                q.SetNet(mapped(pads[q.GetNumber()]))
            label=o.Reference()
            if label.IsVisible():
                t=p.PCB_TEXT(b)
                t.SetLayer(label.GetLayer())
                t.SetText(o.GetReference())
                t.SetMirrored(label.IsMirrored())
                t.SetPosition(label.GetPosition()+delta)
                t.SetTextSize(label.GetTextSize())
                t.SetTextThickness(label.GetTextThickness())
                t.SetTextAngle(label.GetDrawRotation())
                b.Add(t)
        for t in source.GetTracks():
            if t.GetNetname().startswith("/"+sheet+"/"):
                q=t.Duplicate()
                q.Move(delta)
                b.Add(q)
                q.SetNet(mapped(t.GetNetname()))
        for d in source.GetDrawings():
            if isinstance(d,p.PCB_TEXT) and d.GetText() in ["J16","J15"] and abs(m(d.GetPosition())[1]-68)<.5 and d.GetText()==["J16","J15"][(row+col)%2]:
                q=d.Duplicate()
                q.Move(delta)
                b.Add(q)
        for z in source.Zones():
            if z.GetNetname().startswith("/"+sheet+"/"):
                q=p.Cast_to_ZONE(z.Duplicate(False))
                q.UnFill()
                q.Move(delta)
                b.Add(q)
                q.SetNet(mapped(z.GetNetname()))
if len(b.GetFootprints())!=355 or len(b.Zones())!=12:
    raise ValueError("Incomplete panel")
p.SaveBoard(str(target/(name+".kicad_pcb")),b)
settings=json.loads((base/"Sensor-Breakouts.kicad_pro").read_text(encoding="utf8"))
(target/(name+".kicad_pro")).write_text(json.dumps(settings,indent=2)+"\n",encoding="utf8")
