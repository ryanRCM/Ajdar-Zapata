import numpy as np,cv2
def ramp():
    xs=[0,.10,.26,.46,.68,.88,1]; c=np.array([[0,0,0],[38,3,2],[130,10,4],[222,34,8],[255,104,14],[255,176,48],[255,232,150]],float)
    t=np.linspace(0,1,256); return np.stack([np.interp(t,xs,c[:,i]) for i in (2,1,0)],1).astype(np.uint8)
LUT=ramp().reshape(256,1,3)
def color(h,size):
    g=cv2.resize(h,size,interpolation=cv2.INTER_CUBIC)
    im=cv2.LUT(cv2.merge([g,g,g]),LUT)
    s=cv2.resize(im,(size[0]//8,size[1]//8),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),6)
    return cv2.addWeighted(im,1,cv2.resize(s,size,interpolation=cv2.INTER_LINEAR),.55,0)
