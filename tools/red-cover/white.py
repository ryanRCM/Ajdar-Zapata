"""The same cover for a white page (Ryan, 21 Dec 2026 18:27): no glows, solid shapes, soft shadows. After comp.py."""
import cv2,numpy as np,sys
sys.path.insert(0,'/home/claude/ajdar-zapata/tools/flame')
S=2;PAD=60;R='/home/claude/ajdar-zapata/'
M=np.load('/tmp/m.npz'); burger,corn,man,A,Cr=(M[k] for k in('burger','corn','man','A','Cr')); sa=np.load('/tmp/sa.npy'); sc=np.load('/tmp/sc.npy')
C=cv2.imread(R+'menu/alt/cover.png'); H0,W0=C.shape[:2]
def up(i): return cv2.copyMakeBorder(cv2.resize(i,(W0*S,H0*S),interpolation=cv2.INTER_LANCZOS4),0,0,PAD*S,PAD*S,cv2.BORDER_CONSTANT)
def poly(p): m=np.zeros((H0,W0),np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],255,cv2.LINE_AA); return m
# outlines read off the artwork at 3-4x
b=cv2.erode(poly([(580,797),(590,773),(603,780),(601,753),(607,737),(620,707),(637,685),(663,662),(703,647),(743,640),(797,638),(843,645),(887,660),(923,682),(953,710),(968,740),(969,780),(985,783),(988,807),(973,837),(967,853),(978,880),(970,920),(978,953),(973,987),(991,1007),(982,1030),(975,1053),(960,1082),(903,1089),(837,1090),(770,1087),(728,1082),(700,1000),(647,930),(600,930),(620,890),(602,853),(598,837),(602,817)]),np.ones((4,4)))
low=np.zeros((H0,W0),np.uint8); low[775:842,574:612]=255; low[775:842,966:995]=255; low[980:1035,966:995]=255   # the lettuce edges follow the picture
b[(low>0)&(burger==0)]=0
hat=poly([(369.5,270),(371,250),(379,232),(391,215),(410,196),(435,177),(460,165),(485,156),(510,152),(535,151),(560,155),(582,161),(602,171),(615,184),(624,200),(627,220),(625,240),(615,260),(600,280),(581,295),(570,302),(572,325),(462,325),(442,322),(430,329),(415,326),(400,321),(385,310),(375,295)])
bust=poly([(376,400),(392,360),(412,337),(428,327),(460,315),(480,311),(590,319),(602,323),(625,339),(639,375),(639,400)])
mn=cv2.max(hat,bust)
c=cv2.erode(corn,np.ones((3,3))); c[985:]=0; cv2.ellipse(c,(493,1044),(241,126),0,0,360,255,-1,cv2.LINE_AA); c=cv2.max(c,poly([(273,1090),(312,1322),(674,1322),(713,1090)]))
HH,WW=H0*S,(W0+2*PAD)*S
out=np.full((HH,WW,3),255,np.float32); oa=np.zeros((HH,WW),np.float32)
def over(col,al):
    global out,oa
    al=np.clip(al,0,1); n=al+oa*(1-al); out=np.where(n[...,None]>1e-4,(col*al[...,None]+out*(oa*(1-al))[...,None])/np.maximum(n,1e-4)[...,None],255); oa=n
fill=lambda bgr: np.full((HH,WW,3),bgr,np.float32)
def shadow(m,dy=14,s=16,k=.45): over(fill((20,14,20)),np.roll(cv2.GaussianBlur(m,(0,0),s),dy,0)*k)
# title and rays: solid red
r=C[...,2].astype(np.float32); org=np.clip((r-C[...,0].astype(np.float32)-30)/170,0,1)
z=np.zeros((H0,W0),np.float32); z[76:528,80:974]=1; z[:93,:100]=0; z[:93,955:]=0; z[528:632,640:732]=1; z[528:632,700:732]*=(np.arange(528,632)<612)[:,None]; z[1126:1326,90:300]=1; z[1112:1326,690:960]=1
menu=np.zeros((H0,W0),np.uint8); menu[352:530,195:830]=np.where(C[352:530,195:830].min(-1)>95,255,0); n,l,st,_=cv2.connectedComponentsWithStats(menu)
menu=np.where(np.isin(l,[i for i in range(1,n) if st[i,4]>4000]),C.min(-1),0).astype(np.uint8)
near=cv2.dilate(np.where(menu>95,255,0).astype(np.uint8),cv2.getStructuringElement(2,(43,43)))
z[(near>0)]=0; z[cv2.dilate(mn,np.ones((5,5)))>0]=0; z[cv2.dilate(cv2.max(c,b),np.ones((29,29)))>0]=0; org=np.where(org>.42,org,org*np.clip((org-.2)/.22,0,1))
over(fill((26,18,232)),up((org*z*255).astype(np.uint8)).astype(np.float32)/255)
f=lambda m,s=.9: cv2.GaussianBlur(up(m),(0,0),s).astype(np.float32)/255
# the man: his own colours, the scarf red
G=C.copy(); hs=cv2.cvtColor(C,cv2.COLOR_BGR2HSV); sm=((hs[...,0]<19)&(hs[...,1]>150)&(hs[...,2]>90)); sm[:308]=False
fc=poly([(488,300),(575,300),(570,334),(552,336),(500,318)])>0; sm&=~(fc&(hs[...,1]<200)); G[sm]=Cr[sm]
over(up(G).astype(np.float32),f(mn))
# MENU: solid red letters, a white edge and a black drop behind
u=up(menu); L=cv2.GaussianBlur(np.where(u>120,255,0).astype(np.uint8),(0,0),1.2).astype(np.float32)/255
big=cv2.GaussianBlur(cv2.dilate((L>.5).astype(np.uint8)*255,cv2.getStructuringElement(2,(19,19))),(0,0),1.2).astype(np.float32)/255
drop=np.maximum.reduce([np.roll(L,(d,d),(0,1)) for d in range(0,17,2)])
over(fill((255,255,255)),np.maximum(big,cv2.GaussianBlur(cv2.dilate(drop,np.ones((17,17))),(0,0),1.2))); over(fill((14,10,16)),drop); over(fill((26,18,232)),L)
shadow(sa); over(sc.astype(np.float32),sa)
bf=f(b); shadow(bf); over(up(np.where(b[...,None]>0,C,C)).astype(np.float32),bf)
cf=f(c); shadow(cf); 
K=C.copy(); cu=c>0; cu[:1140]=False; w_=(C.min(-1)>120); K[cu&~w_&(poly([(262,1090),(300,1130),(400,1165),(500,1172),(600,1165),(690,1130),(720,1090),(720,1330),(262,1330)])>0)]=0; tmp=np.where((K.sum(-1)==0)[...,None]&cu[...,None],Cr,C)
over(up(tmp).astype(np.float32),cf)
img=np.dstack([np.clip(out,0,255),np.clip(oa,0,1)*255]).astype(np.uint8)[74*S:1326*S]
cv2.imwrite('art-white.png',img)
# frame: solid red, see-through
fr=cv2.imread('frame-red.png').astype(np.float32); m=fr.max(-1); a=np.clip(m/200,0,1); cv2.imwrite('frame-white.png',np.dstack([np.clip(fr/np.maximum(a,.05)[...,None],0,255),a*255]).astype(np.uint8))
# fire as a see-through layer: red edges, orange and yellow hearts
raw=np.memmap('/home/claude/work/fire.raw',np.uint8).reshape(-1,412,3840)
h=cv2.resize(cv2.GaussianBlur(np.ascontiguousarray(raw[60,:398,300:1500]),(0,0),.8),(2000,1100),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
xs=[0,.3,.5,.72,.95]; cols=[(30,20,225),(26,22,232),(18,70,245),(30,150,255),(90,215,255)]
fi=np.stack([np.interp(h,xs,[q[i] for q in cols]) for i in range(3)],-1); al=np.clip((h-.07)/.26,0,1)**1.1
cv2.imwrite('fire-white.png',np.dstack([fi,al*255]).astype(np.uint8))
v=img.astype(np.float32); cv2.imwrite('art_w.jpg',cv2.resize((v[...,:3]*v[...,3:]/255+255-v[...,3:]).astype(np.uint8),None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
