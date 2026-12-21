"""Puts the fire behind the words and films each TV: python3 tools/flame/film.py <work dir> still|film
The work dir holds words-1.png, words-2.png (shot.cjs) and fire.raw (fire.c). A 6 s loop with no jump."""
import cv2,numpy as np,sys,subprocess,os
sys.path.insert(0,os.path.dirname(__file__))
from col import color
D=sys.argv[1]+'/'; N,X,FPS=150,30,25; SW,SH,CUT=3840,412,398
raw=np.memmap(D+'fire.raw',np.uint8).reshape(-1,SH,SW)
def heat(i):
    if i<X:
        t=i/X; return cv2.addWeighted(raw[i,:CUT],t,raw[N+i,:CUT],1-t,0)
    return np.ascontiguousarray(raw[i,:CUT])
FH=560
fade=(np.clip(np.linspace(0,3,FH),0,1)*255).astype(np.uint8); FADE=cv2.merge([np.repeat(fade[:,None],1920,1)]*3)
TH=230; g=(np.linspace(1,0,TH)**1.2*150).astype(np.uint8); TOP=cv2.merge([np.repeat(g[:,None],1920,1)]*3)
rng=np.random.default_rng(7)
E=[(rng.uniform(0,1920),rng.uniform(0,1),rng.integers(1,3),rng.uniform(8,34),rng.integers(1,4),rng.uniform(0,6.28),rng.uniform(1.0,2.6),rng.uniform(420,1080)) for _ in range(110)]
def embers(c,i,half):
    t=i/N
    lay=np.zeros((540,960,3),np.uint8)
    for x,ph,sp,am,f,p,r,ht in E[half*55:half*55+55]:
        q=(t*sp+ph)%1; y=1080-ht*q; xx=x+am*np.sin(6.2832*(f*t)+p)+30*q; a=(1-q)**1.1*min(1,q*12)*(.75+.25*np.sin(6.2832*5*f*t+p))
        col=(int(40*a),int(150*a),int(255*a))
        cv2.circle(lay,(int(xx*4),int(y*4)),int(r*4),col,-1,cv2.LINE_AA,3)
    gl=cv2.GaussianBlur(lay,(0,0),3.2)
    return cv2.add(c,cv2.resize(cv2.add(lay,cv2.convertScaleAbs(gl,alpha=2.6)),(1920,1080),interpolation=cv2.INTER_LINEAR))
def words(p,half):
    a=cv2.imread(p,-1); al=a[:,:,3]
    m=cv2.dilate((al>40).astype(np.uint8)*255,cv2.getStructuringElement(cv2.MORPH_RECT,(33,17)))
    m=cv2.GaussianBlur(m,(0,0),15).astype(np.float32)/255      # behind the words the fire is turned down
    sh=cv2.GaussianBlur(cv2.dilate(al,np.ones((5,5))),(0,0),2.5).astype(np.float32)/255   # and a dark edge round the letters
    d=((1-.78*m)*(1-.6*sh)*255).astype(np.uint8); al3=cv2.merge([al]*3)
    w={'dim':cv2.merge([d]*3),'inv':255-al3,'pre':cv2.multiply(a[:,:,:3],al3,scale=1/255.)}
    # the shine: runs once a loop across the photos, headings and logo (everything orange), never the ingredients
    b=w['pre'].astype(int); o=((b[:,:,2]>190)&(b[:,:,0]<70)&(b[:,:,1]<185)).astype(np.uint8)*255; w['shine']=cv2.min(cv2.GaussianBlur(cv2.medianBlur(o,9),(0,0),4),al)//2+cv2.min(cv2.morphologyEx(o,cv2.MORPH_OPEN,np.ones((3,3))),al)*(cv2.medianBlur(o,9)>0)//2; return w
YY,XX=np.mgrid[0:1080,0:1920]; DIAG=(XX+YY*.45).astype(np.float32)
def frame(i,half,W):
    h=heat(i); h2=np.ascontiguousarray(h[:,1920*half:1920*half+1920])
    c=np.full((1080,1920,3),(3,4,7),np.uint8)
    c[1080-FH:]=cv2.add(c[1080-FH:],cv2.multiply(color(h2,(1920,FH)),FADE,scale=1/255.))
    t=heat((i+70)%N)[:, ::-1]; t=cv2.flip(np.ascontiguousarray(t[:,1920*half:1920*half+1920]),0)
    c[:TH]=cv2.add(c[:TH],cv2.multiply(color(t,(1920,FH))[:TH],TOP,scale=1/255.))
    c=embers(c,i,half)
    c=cv2.multiply(c,W['dim'],scale=1/255.)
    c=cv2.add(cv2.multiply(c,W['inv'],scale=1/255.),W['pre'])
    pos=(i/N*2-half)*2500-60                       # left TV first, then the right one
    if -200<pos<2700:
        s=np.exp(-((DIAG-pos)/46)**2); s=(s*W['shine']*.42).astype(np.uint8); c=cv2.add(c,cv2.merge([s]*3))
    return c
if __name__=='__main__':
    for h in (0,1):
        W=words(D+f'words-{h+1}.png',h)
        if sys.argv[2]=='still': cv2.imwrite(D+f'still-{h+1}.jpg',frame(120-75*h,h,W),[cv2.IMWRITE_JPEG_QUALITY,90]); continue
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -profile:v high -level 4.1 -crf 19 -maxrate 14M -bufsize 14M -preset medium -movflags +faststart {D}tv{h+1}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(N): p.stdin.write(frame(i,h,W).tobytes())
        p.stdin.close(); p.wait()
