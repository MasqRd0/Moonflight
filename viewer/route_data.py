"""Rebase the actual flight poses into the coordinate systems of the editable study sets."""
import csv,json,math
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'output'
# Source section cuts and the independent datum translations in exhibits.py.
blocks=[
 ('A',1,3840,(0,0,0)),('B',3841,4980,(-2910,200,230)),
 ('C1',4981,5520,(-4220,0,245)),('C2',5521,6660,(-4200,-1140,245)),
 ('D',6661,8190,(-2910,1543,239)),('E',8191,9173,(-4220,1440,166)),
 ('F',9174,9389,(1935,-575,512)),('G',9390,9720,(1935,490,531))]
def rebased_poses():
    with (out/'Camera_60fps.csv').open(encoding='utf-8-sig') as cam:
        data=[list(map(float,row)) for row in list(csv.reader(cam))[1:]]
    assert len(data)==9720
    rooms={}
    for region,start,end,shift in blocks:
        track=[]
        for k in range(start,end+1):
            row=data[k-1];assert row[0]==k
            w,x,y,z=row[6:10]
            m=w*w+x*x+y*y+z*z
            # World direction of the local camera's negative Z axis.
            look=[-2*(x*z+y*w)/m,-2*(y*z-x*w)/m,2*(x*x+y*y)/m-1]
            assert abs(sum(a*a for a in look)-1)<1e-6
            point=[round(a+b,6) for a,b in zip(row[3:6],shift)]
            track.append([*point,*(round(q,7) for q in look)])
        rooms[region]=[start,end,track]
    assert sum(len(v[2]) for v in rooms.values())==9720
    return rooms
if __name__=='__main__':print(len(json.dumps(rebased_poses(),separators=(',',':'))))

