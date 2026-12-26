import cv2,numpy as np,glob,sys
from PIL import Image
D='/home/claude/work/fx';import os;os.makedirs(D,exist_ok=True)
fs=sorted(glob.glob('*.webp'))
def key(f):
  a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2];m=np.maximum(r,b)
  bg=np.median(a[:40].reshape(-1,3),0);ex=(g-m)/(bg[1]-max(bg[0],bg[2]))
  al=1-np.clip((ex-.04)/.86,0,1);return a,al,bg
def fin(a,al,bg):
  A=np.maximum(al,.02)[...,None];c=np.clip((a-bg*(1-A))/A,0,255);m=np.maximum(c[...,0],c[...,2]);c[...,1]=np.minimum(c[...,1],np.maximum(m,0)+0)
  w=np.clip((1-al)/.25,0,1);c[...,1]=np.minimum(c[...,1],c[...,1]*(1-w)+w*(.68*c[...,0]+.32*c[...,2]))
  return np.dstack([c,al*255]).clip(0,255).astype(np.uint8)
def save(im,n,h):
  ys,xs=np.where(im[...,3]>16);im=im[ys.min():ys.max()+1,xs.min():xs.max()+1];p=Image.fromarray(im);s=h/im.shape[0];p=p.resize((round(im.shape[1]*s),h),Image.LANCZOS);p.save(f'{D}/{n}.webp',quality=86,method=6);print(n,p.size,os.path.getsize(f'{D}/{n}.webp'))
a,al,bg=key(fs[0]);o=fin(a,al,bg);W=o.shape[1]
for i,(n,x0,x1) in enumerate([('gb0',40,530),('gb1',540,1150),('gb2',1160,1680),('gb3',1690,2260)]):save(o[:,x0:x1],n,380 if i in(1,2) else 300)
a,al,bg=key(fs[1])
# 打勾是綠色的，不能去背
yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];k=2288/1400;c=(xx-286*k)**2+(yy-232*k)**2<(38*k)**2
o=fin(a,al,bg);o[c]=np.dstack([a,np.full(al.shape,255.)])[c].astype(np.uint8)

def bb(im):
  ys,xs=np.where(im[...,3]>16);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
def sv(im,box,n,sc):
  x0,y0,x1,y1=box;p=Image.fromarray(im[y0:y1,x0:x1]);p=p.resize((round(p.width*sc),round(p.height*sc)),Image.LANCZOS);p.save(f'{D}/{n}.webp',quality=86,method=6);print(n,box,p.size,os.path.getsize(f'{D}/{n}.webp'))
r1=o.copy();r1[:,560:]=0;r1[:,:20]=0;B1=bb(r1);SC=380/(B1[3]-B1[1]);sv(r1,B1,'rf1',SC)
r2=o.copy();r2[:,:630]=0;r2[:,1130:]=0;B2=bb(r2)
# 失敗鐵砧用同樣大小的框，木樁底部、中心對齊
cx1=(20+0)*0+ (240+1290)/2/3+40;cx2=535*k;dx=round(cx2-cx1);B2=(B1[0]+dx,B2[3]-(B1[3]-B1[1]),B1[2]+dx,B2[3]);sv(r2,B2,'rf2',SC)
sh=o.copy();sh[:,:1745]=0;sh[:360]=0;sv(sh,bb(sh),'rf4',SC*.9)
P=lambda L:(np.array([(x/3+40,y/3+380) for x,y in L])*16).round().astype(np.int32)
AN=[(108,570),(360,510),(356,438),(600,393),(820,366),(1130,353),(1374,418),(1360,547),(1147,674),(1147,702),(1070,727),(1037,770),(1047,820),(1167,905),(1250,945),(1272,975),(1277,1120),(1290,1180),(1272,1232),(1180,1287),(1030,1328),(850,1358),(700,1372),(560,1348),(440,1308),(330,1268),(238,1182),(263,1100),(256,970),(300,930),(385,895),(470,862),(490,815),(380,797),(230,742),(140,655)]
HM=[(655,285),(712,210),(702,195),(738,138),(780,138),(808,90),(862,80),(962,148),(945,182),(913,214),(915,228),(1140,372),(1134,420),(1098,457),(1068,452),(862,308),(818,370),(790,382),(725,350),(664,307)]
def mask(L):
  m=np.zeros(o.shape[:2],np.uint8);cv2.fillPoly(m,[P(L)],255,cv2.LINE_AA,4);return m
hm=mask(HM);h=o.copy();h[...,3]=hm;sv(h,bb(h),'rfh',SC)
am=np.minimum(mask(AN),np.where(yy>700,(np.clip((al-.6)/.35,0,1)*255),255)).astype(np.uint8);n=o[...,:3].copy()
hole=cv2.dilate(hm,np.ones((9,9)));n=cv2.inpaint(n,hole,7,cv2.INPAINT_TELEA)
cv2.polylines(n,[P([(364,440),(600,398),(820,371),(1130,358),(1370,422)])],False,(26,18,20),6,cv2.LINE_AA,4)
n=np.dstack([n,am]);sv(n,B1,'rf0',SC)
# 黑煙：失敗圖上半部，去掉叉叉和劍
s5=o.copy();s5[:,:640]=0;s5[:,1010:]=0;c2=(xx-642*k)**2+(yy-232*k)**2<(44*k)**2;s5[c2]=0
f=np.clip((275*k-yy)/(35*k),0,1);s5[...,3]=(s5[...,3]*f).astype(np.uint8);sv(s5,bb(s5),'rf5',SC)
a,al,bg=key(fs[0]);o=fin(a,al,bg);SCR=[(731,212),(742,200),(768,195),(782,203),(790,222),(806,252),(816,264),(826,254),(842,247),(848,258),(836,268),(848,276),(842,284),(828,281),(842,292),(861,306),(858,322),(838,336),(818,338),(806,328),(800,308),(788,292),(780,300),(772,312),(763,306),(766,292),(757,290),(760,280),(776,272),(766,256),(752,238),(736,228)]
m=np.zeros(o.shape[:2],np.uint8);cv2.fillPoly(m,[(np.array(SCR)*k*16).astype(np.int32)],255,cv2.LINE_AA,4);s=o.copy();s[...,3]=np.minimum(m,o[...,3]);x0,y0,x1,y1=bb(s);d=max(x1-x0,y1-y0);cx,cy=(x0+x1)//2,(y0+y1)//2;sv(s,(cx-d//2,cy-d//2,cx+d//2,cy+d//2),'rfsc',112/d)
