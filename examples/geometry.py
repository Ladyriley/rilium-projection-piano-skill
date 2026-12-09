"""Camera pixels to normalized table and eight piano keys; no contact inference."""
import math
WHITE=(60,62,64,65,67,69,71,72)
BLACK=((61,0),(63,1),(66,3),(68,4),(70,5))

def homography(corners):
    if len(corners)!=4 or any(len(p)!=2 or not all(math.isfinite(float(v)) for v in p) for p in corners):
        raise ValueError("Expected TL TR BR BL camera pixel corners")
    src=[[float(v) for v in p] for p in corners]
    area=abs(sum(src[i][0]*src[(i+1)%4][1]-src[(i+1)%4][0]*src[i][1] for i in range(4)))/2
    if area<100: raise ValueError("Degenerate tabletop")
    rows=[]
    for (x,y),(u,v) in zip(src,((0,0),(1,0),(1,1),(0,1))):
        rows += [[x,y,1,0,0,0,-u*x,-u*y,u],[0,0,0,x,y,1,-v*x,-v*y,v]]
    for col in range(8):
        pivot=max(range(col,8),key=lambda r:abs(rows[r][col]))
        if abs(rows[pivot][col])<1e-12: raise ValueError("Degenerate transform")
        rows[col],rows[pivot]=rows[pivot],rows[col]
        scale=rows[col][col]; rows[col]=[v/scale for v in rows[col]]
        for r in range(8):
            if r!=col:
                factor=rows[r][col]; rows[r]=[a-factor*b for a,b in zip(rows[r],rows[col])]
    h=[row[-1] for row in rows]+[1.]
    return [h[:3],h[3:6],h[6:]]

def map_point(H,x,y):
    p=[row[0]*x+row[1]*y+row[2] for row in H]
    return None if abs(p[2])<1e-9 else (p[0]/p[2],p[1]/p[2])

def note_at(u,v):
    if not (0<=u<1 and 0<=v<1): return None
    if v<.62:
        for note,i in BLACK:
            if abs(u-(i+1)/8)<.035: return note
    return WHITE[min(7,int(u*8))]
