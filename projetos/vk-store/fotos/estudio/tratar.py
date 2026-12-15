"""Padroniza a foto da marca: aparelho laranja em fundo quase preto."""
import cv2,numpy as np
i=cv2.imread("34624327.jpg"); h,w=i.shape[:2]; print(w,h)
v=cv2.cvtColor(i,cv2.COLOR_BGR2HSV)
m=((v[...,1]>95)&(v[...,0]<25)).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)))
n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+s[1:,4].argmax()).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(61,61)))
c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m=cv2.drawContours(m*0,c,-1,1,-1)
p=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(151,151)))
p=(cv2.GaussianBlur(p.astype(np.float32),(0,0),18)>.55).astype(np.float32)
t=np.clip((np.arange(h)-2150)/250,0,1)[:,None]   # embaixo a foto já é desfocada: borda mais macia
a=(cv2.GaussianBlur(m.astype(np.float32),(0,0),3)*(1-t)+cv2.GaussianBlur(cv2.erode(p,np.ones((17,17))),(0,0),13)*t)[...,None]
g=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),12)
bg=(g*.14)[...,None]*np.array([1,.98,.97]); o=i*a+bg*(1-a)
cv2.imwrite("marca-17pro-laranja.jpg",np.clip(o,0,255).astype(np.uint8),[1,94])
b=cv2.imread("31059294.jpg"); H,W=b.shape[:2]; y=int(H*.295); ch=H-y; cw=int(ch*.8)
cv2.imwrite("claro-pro-branco.jpg",b[y:,W-cw:],[1,94])
