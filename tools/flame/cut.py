"""How the photos in tools/flame/pics were cut out of Ryan's own photo and cover (done once; writes to the current folder)."""
import cv2,numpy as np,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../menu/')
def gc(src,box,poly,name,it=8,feather=1.0,neg=()):
    im=cv2.imread(src); x0,y0,x1,y1=box; c=im[y0:y1,x0:x1]
    P=np.array(poly,np.int32)-[x0,y0]
    m=np.full(c.shape[:2],cv2.GC_BGD,np.uint8)
    full=np.zeros_like(m); cv2.fillPoly(full,[P],255)
    m[full>0]=cv2.GC_PR_FGD
    core=cv2.erode(full,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(51,51)))
    m[core>0]=cv2.GC_FGD
    band=(full>0)&(cv2.erode(full,np.ones((9,9)))==0); m[band]=cv2.GC_PR_BGD
    cv2.grabCut(c,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK)
    a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(a); k=1+np.argmax(s[1:,4]); a=np.where(l==k,255,0).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((7,7))); 
    cs,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); a[:]=0; cv2.drawContours(a,cs,-1,255,-1)
    a=cv2.erode(cv2.GaussianBlur(a,(0,0),2),np.ones((3,3))); a=np.clip((a.astype(float)-90)*255/120,0,255).astype(np.uint8)
    cv2.imwrite(name,np.dstack([c,a]))
P=R+'leaflet/photo.jpg'
gc(P,(0,590,520,1065),[(20,780),(30,700),(110,620),(260,595),(400,630),(480,700),(492,770),(500,820),(485,860),(492,920),(490,1010),(400,1050),(385,985),(345,1030),(220,1055),(60,1030),(25,970),(20,860),(8,840)],'burger.png')
gc(P,(550,685,1086,1110),[(640,760),(720,690),(860,705),(1000,790),(1085,890),(1085,960),(1040,1000),(1000,1000),(860,1108),(700,1085),(560,1020),(550,950),(600,880),(660,850)],'wraps.png')
gc(P,(130,980,710,1320),[(135,1100),(215,1075),(215,1045),(285,1010),(395,980),(450,990),(520,1000),(560,1040),(635,1050),(680,1105),(705,1110),(645,1255),(300,1318),(195,1245)],'fries.png')
C=R+'alt/cover.png'
gc(C,(240,815,745,1325),[(245,1000),(330,925),(425,915),(425,850),(500,820),(590,825),(615,900),(620,925),(720,960),(738,1030),(715,1110),(682,1322),(305,1322),(255,1090)],'corn.png')
gc(C,(575,635,995,1100),[(580,790),(615,720),(700,650),(800,638),(920,670),(970,740),(990,800),(975,880),(990,1000),(970,1075),(850,1095),(735,1088),(738,1000),(700,950),(620,925),(612,860)],'giantburger.png')
gc(C,(60,535,625,1115),[(65,830),(100,760),(250,660),(480,545),(580,565),(622,650),(600,740),(510,800),(430,850),(425,915),(330,925),(248,1000),(258,1045),(120,1110),(80,1070)],'doner.png')
gc(C,(365,150,645,400),[(367,280),(385,215),(480,165),(560,152),(625,190),(628,230),(590,300),(590,340),(625,350),(640,385),(500,398),(380,372),(410,325)],'man.png')
