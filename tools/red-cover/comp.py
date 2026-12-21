import cv2,numpy as np,sys
sys.path.insert(0,'/home/claude/ajdar-zapata/tools/flame')
S=2;PAD=60
R='/home/claude/ajdar-zapata/'
# ---- the sandwich, cut out
O=cv2.imread('sand_raw.png'); h,w=O.shape[:2]
poly=np.array([(55,740),(70,640),(170,470),(330,360),(440,315),(600,300),(720,165),(860,85),(1050,25),(1200,30),(1320,110),(1370,215),(1355,290),(1330,330),(1320,370),(1290,480),(1255,560),(1200,620),(960,700),(945,790),(760,850),(640,945),(600,1010),(400,1110),(230,1200),(150,1180),(100,1040),(90,930),(80,870)],np.int32)
m=np.full((h,w),0,np.uint8); f=np.zeros((h,w),np.uint8); cv2.fillPoly(f,[poly],255); f2=cv2.dilate(f,np.ones((9,9)))
m[f2>0]=cv2.GC_PR_FGD; m[(f2>0)&(cv2.erode(f,np.ones((15,15)))==0)]=cv2.GC_PR_BGD; m[cv2.erode(f,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(75,75)))>0]=cv2.GC_FGD
cv2.grabCut(O,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
a=np.where((m==1)|(m==3),255,0).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((9,9)))
n,l,st,_=cv2.connectedComponentsWithStats(a); a=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((25,25)))
a=cv2.GaussianBlur(cv2.erode(a,np.ones((5,5))),(0,0),1.6)
# ---- canvas in cover coordinates (x2), with room at the sides
C=cv2.imread(R+'menu/alt/cover.png'); H0,W0=C.shape[:2]
def up(i): return cv2.copyMakeBorder(cv2.resize(i,(W0*S,H0*S),interpolation=cv2.INTER_LANCZOS4),0,0,PAD*S,PAD*S,cv2.BORDER_CONSTANT)
def red(i):
    f=i.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]
    g2=b+(g-b)*.13; sat=1-np.minimum(b,g)/np.maximum(r,1); r2=r*(1-.05*np.clip(sat,0,1)); b2=b+(g-b)*.10
    # keep near-white cores white
    return np.clip(np.stack([b2,g2,r2],-1),0,255).astype(np.uint8)
def place(name,box):
    p=cv2.imread(R+f'tools/flame/pics/{name}.png',-1); m=np.zeros((H0,W0),np.uint8); x0,y0,x1,y1=box; m[y0:y1,x0:x1]=p[:,:,3]; return m
burger=place('giantburger',(575,635,995,1100)); corn=place('corn',(240,815,745,1325)); man=place('man',(365,150,645,400))
corntop=corn.copy(); corntop[1168:]=0
# rim of the cup below 1168 curves: keep what is bright or yellow there out of the red shift is not needed
keep=cv2.max(cv2.max(burger,corntop),man)
# the fork between burger and corn, and the burger's hidden left edge: natural colours too
z=np.zeros((H0,W0),np.uint8); cv2.fillPoly(z,[np.array([(590,790),(760,780),(760,1000),(735,1090),(700,1000),(600,930)],np.int32)],255); keep=cv2.max(keep,z)
Cr=red(C)
sc=man.copy(); sc[:318]=0                                    # his scarf goes red
hsv=cv2.cvtColor(C,cv2.COLOR_BGR2HSV); org=((hsv[...,0]>5)&(hsv[...,0]<17)&(hsv[...,1]>190)&(hsv[...,2]>120)).astype(np.uint8)*255
band=corn.copy(); band[:1140]=0; band=cv2.bitwise_and(band,(((hsv[...,0]<22)&(hsv[...,1]>170)).astype(np.uint8)*255)); band=cv2.dilate(band,np.ones((3,3))); band[:,:300]=0; bandz=np.zeros_like(band); cv2.fillPoly(bandz,[np.array([(262,1090),(300,1130),(400,1165),(500,1172),(600,1165),(690,1130),(720,1090),(720,1330),(262,1330)],np.int32)],255); band=cv2.bitwise_and(corn,bandz)
sc=cv2.bitwise_and(sc,cv2.dilate(org,np.ones((2,2))))
keep=cv2.subtract(keep,sc); keep=cv2.subtract(keep,band)
k=cv2.GaussianBlur(cv2.erode(keep,np.ones((3,3))),(0,0),1.2).astype(np.float32)[...,None]/255
A=(C*k+Cr*(1-k)).astype(np.uint8)
# what stays: title, man, MENU, rays, burger, corn; the doner, its label and the burger's label go (drawn again)
al=np.zeros((H0,W0),np.uint8); al[76:528,80:974]=255; al[:93,:100]=0; al[:93,955:]=0
al[528:640,600:738]=255                                      # rays between the sandwich and the burger
gl=np.zeros_like(al); cv2.fillPoly(gl,[np.array([(560,800),(570,700),(640,625),(745,612),(990,640),(990,1110),(700,1120),(745,1326),(230,1326),(230,1115),(245,960),(330,900),(420,900),(415,810),(520,790)],np.int32)],255)
al=cv2.max(al,gl); al[1124:1326,90:300]=255; al[1108:1326,690:970]=255; lab=np.zeros_like(al); cv2.fillPoly(lab,[np.array([(738,528),(990,528),(990,668),(905,655),(860,640),(800,636),(745,652)],np.int32)],255); al[(lab>0)&(cv2.dilate(burger,np.ones((3,3)))==0)]=0; al[1090:1124,:200]=0
al[1310:]=(al[1310:]*np.clip(np.linspace(1,0,H0-1310)*0+1,0,1)[:,None]).astype(np.uint8); al[1326:]=0
soft=cv2.GaussianBlur(al,(0,0),5); soft=cv2.min(soft,cv2.dilate(al,np.ones((3,3))))
lum=A.max(-1).astype(np.float32); own=np.clip((lum-14)/70,0,1)   # black there is see-through, so the fire shows behind
solid=cv2.max(cv2.max(burger,corn),man); ownA=np.maximum(own*255,cv2.GaussianBlur(solid,(0,0),1)).astype(np.uint8)
ownA=(ownA.astype(np.float32)*soft/255).astype(np.uint8)
B=up(A).astype(np.float32); Ba=up(ownA).astype(np.float32)/255
# un-premultiply the glow so it keeps its strength
B=np.clip(B/np.maximum(np.maximum(up(own.astype(np.float32)),up(solid).astype(np.float32)/255),.12)[...,None],0,255)
HH,WW=B.shape[:2]
out=np.zeros((HH,WW,3),np.float32); oa=np.zeros((HH,WW),np.float32)
def over(c,al):
    global out,oa
    n=al+oa*(1-al); out=np.where(n[...,None]>1e-4,(c*al[...,None]+out*(oa*(1-al))[...,None])/np.maximum(n,1e-4)[...,None],0); oa=n
sx,sy=(-50+PAD)*S,520*S
sa=np.zeros((HH,WW),np.float32); sa[sy:sy+h,sx:sx+w]=a/255.
sc_=np.zeros((HH,WW,3),np.float32); hv=cv2.cvtColor(O,cv2.COLOR_BGR2HSV).astype(np.float32); hv[...,1]=np.clip(hv[...,1]*1.10,0,255); v=hv[...,2]/255; hv[...,2]=np.clip(v+.28*v*(1-v)*(2*v-.55)*1.6,0,1)*255; sc_[sy:sy+h,sx:sx+w]=cv2.cvtColor(hv.astype(np.uint8),cv2.COLOR_HSV2BGR)
# rays and lettering first, a red glow round the sandwich, the sandwich, then the burger and corn in front
over(B,Ba)
gw=cv2.GaussianBlur(cv2.dilate(sa,np.ones((9,9))),(0,0),16)*.85
over(np.full((HH,WW,3),(16,24,235),np.float32),np.clip(gw,0,1)*(1-0))
over(sc_,sa)
front=cv2.GaussianBlur(up(cv2.max(burger,cv2.max(corn,cv2.erode(z,np.ones((3,3)))))),(0,0),1).astype(np.float32)/255
# the zone polygon only where the picture is not black
front=np.minimum(front,np.maximum(np.clip((up(A).max(-1).astype(np.float32)-10)/30,0,1),up(cv2.max(burger,corn)).astype(np.float32)/255))
top=np.zeros((HH,WW),bool); top[:528*S]=True
over(np.where(top[...,None],B,up(A).astype(np.float32)),np.where(top,Ba,front))
crop=(slice(74*S,1326*S),slice(None))
img=np.dstack([np.clip(out,0,255),np.clip(oa,0,1)*255]).astype(np.uint8)[crop]
cv2.imwrite('art.png',img); print(img.shape)
np.save('/tmp/sa.npy',sa); np.save('/tmp/sc.npy',sc_.astype(np.uint8)); np.savez_compressed('/tmp/m.npz',burger=burger,corn=corn,man=man,A=A,Cr=Cr)
# ---- frame, red
fr=cv2.imread(R+'menu/alt/frame-rule.png'); cv2.imwrite('frame-red.png',red(fr))
# ---- fire for the front
from col import color,LUT
raw=np.memmap('/home/claude/work/fire.raw',np.uint8).reshape(-1,412,3840)
hs=raw[60,:398,300:1500]; hs=cv2.GaussianBlur(np.ascontiguousarray(hs),(0,0),.8)
fi=color(hs,(2400,1750)); fi=red(fi)*1.0; fi[...,1]=np.clip(fi[...,1]+.33*color(hs,(2400,1750))[...,1],0,255)
cv2.imwrite('fire.jpg',fi.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
t=img; aa=t[...,3:]/255.; cv2.imwrite('art_t.jpg',cv2.resize((t[...,:3]*aa).astype(np.uint8),None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
