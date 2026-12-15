"""Recorte de aparelho (GrabCut + contorno suavizado). Uso: python3 recortar.py foto saida x0 y0 x1 y1  (caixa em fração 0-1)"""
import cv2,sys,numpy as np
im=cv2.imread(sys.argv[1]);H,W=im.shape[:2];s=900/max(H,W);sm=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);h,w=sm.shape[:2]
x0,y0,x1,y1=[float(v) for v in sys.argv[3:7]];X0,Y0,X1,Y1=int(x0*w),int(y0*h),int(x1*w),int(y1*h)
m=np.full((h,w),cv2.GC_BGD,np.uint8);m[Y0:Y1,X0:X1]=cv2.GC_PR_FGD
dx,dy=int((X1-X0)*.16),int((Y1-Y0)*.1);m[Y0+dy:Y1-dy,X0+dx:X1-dx]=cv2.GC_FGD
cv2.grabCut(sm,m,None,np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_MASK)
b=((m==1)|(m==3)).astype(np.uint8)*255
k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
b=cv2.morphologyEx(cv2.morphologyEx(b,cv2.MORPH_CLOSE,k(25)),cv2.MORPH_OPEN,k(45))
c=max(cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
hull=cv2.convexHull(c);a=np.zeros((h,w),np.uint8);cv2.drawContours(a,[hull],-1,255,-1)
a=cv2.erode(a,k(5));a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(a,(0,0),5);a=np.clip((a.astype(float)-110)*7,0,255).astype(np.uint8)
ys,xs=np.where(a>0);o=np.dstack([im,a])[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite(sys.argv[2],o);print(sys.argv[2],o.shape)
