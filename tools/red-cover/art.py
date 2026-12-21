import cv2,numpy as np
S=2; PAD=60   # cover px of room added at each side
C=cv2.imread('/home/claude/ajdar-zapata/menu/alt/cover.png'); h,w=C.shape[:2]
C2=cv2.copyMakeBorder(cv2.resize(C,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4),0,0,PAD*S,PAD*S,cv2.BORDER_CONSTANT)
ph=cv2.imread('/mnt/user-data/uploads/4b6cdb27-image.jpg')
s=cv2.SIFT_create(8000,contrastThreshold=.02); m=np.zeros((h,w),np.uint8); m[72:1326,67:987]=255
k1,d1=s.detectAndCompute(cv2.cvtColor(ph,6),None); k2,d2=s.detectAndCompute(cv2.cvtColor(C,6),m)
g=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.75*b.distance]
P=np.float32([k1[a.queryIdx].pt for a in g]);Q=(np.float32([k2[a.trainIdx].pt for a in g])+[PAD,0]).astype(np.float32)*S
H,_=cv2.findHomography(P,Q,cv2.RANSAC,6)
W=cv2.warpPerspective(ph,H,(C2.shape[1],C2.shape[0]),flags=cv2.INTER_CUBIC)
# learn photo -> artwork colours from the burger and the corn, which are on both
def box(a,x0,y0,x1,y1): return a[y0*S:y1*S,(x0+PAD)*S:(x1+PAD)*S]
X,Y=[],[]
for b in [(610,660,975,900),(280,950,710,1150),(740,900,970,1090)]:
    X.append(cv2.GaussianBlur(box(W,*b),(0,0),4)[::5,::5].reshape(-1,3));Y.append(cv2.GaussianBlur(box(C2,*b),(0,0),4)[::5,::5].reshape(-1,3))
X=np.vstack(X)/255.;Y=np.vstack(Y)/255.
def F(x): r,g_,b=x[:,0],x[:,1],x[:,2]; return np.stack([np.ones_like(r),r,g_,b,r*r,g_*g_,b*b,r*g_,g_*b,r*b],1)
A=F(X);w_=np.ones(len(X))
for _ in range(6):
    B=np.linalg.lstsq(A*w_[:,None],Y*w_[:,None],rcond=None)[0]; e=np.abs(A@B-Y).max(1); w_=1/(1+(e/.08)**2)
x0,y0,x1,y1=-50,520,650,1130
I=box(W,x0,y0,x1,y1); D=cv2.bilateralFilter(I,7,18,3)   # calms the print's dots
O=np.clip(F(D.reshape(-1,3)/255.)@B,0,1).reshape(D.shape); O=(O*255).astype(np.uint8)
O=cv2.addWeighted(O,1.45,cv2.GaussianBlur(O,(0,0),2.2),-.45,0)
cv2.imwrite('sand_raw.png',O); print(O.shape)
