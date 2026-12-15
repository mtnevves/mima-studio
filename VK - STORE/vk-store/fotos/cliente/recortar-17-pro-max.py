"""Recorta o seminovo 17 Pro Max azul da foto do cliente: tira a mão e o fundo, endireita a perspectiva
e cobre a etiqueta de estoque com a cor do próprio vidro. O original fica intacto.
Uso, nesta pasta: python3 recortar-17-pro-max.py   -> seminovo-17-pro-max-azul-recorte.png"""
import cv2, numpy as np
im = cv2.imread("seminovo-17-pro-max-azul-2026-12-15.jpg")
# bordas do aparelho medidas na foto (dois pontos por lado)
E, D = ((306, 540), (319.5, 1060)), ((599, 540), (627.5, 1060))
T, B = ((350, 480.7), (547.5, 488)), ((377.5, 1135.7), (580, 1122))
def cruza(a, b):
    r = lambda p: np.cross([*p[0], 1], [*p[1], 1]); q = np.cross(r(a), r(b)); return q[:2] / q[2]
W, H, R, M = 620, 1299, 102, 3            # proporção real do aparelho (78 x 163,4 mm), raio do canto, recuo da borda
src = np.float32([cruza(T, E), cruza(T, D), cruza(B, D), cruza(B, E)])
h = cv2.getPerspectiveTransform(src, np.float32([[0, 0], [W, 0], [W, H], [0, H]]))
f = cv2.warpPerspective(im, h, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
# etiqueta: preenche a área com a continuação da cor em volta
et = cv2.perspectiveTransform(np.float32([[[404, 1060], [564, 1050], [567, 1110], [406, 1122]]]), h)[0]
x0, y0 = et.min(0).astype(int) - 8; x1, y1 = et.max(0).astype(int) + 14
sv = cv2.GaussianBlur(f, (9, 1), 0).astype(np.float32); t = np.linspace(0, 1, x1-x0)[None, :, None]
z = sv[y0:y1, x0-6:x0-5] * (1-t) + sv[y0:y1, x1+5:x1+6] * t          # linha a linha, de um lado ao outro
topo = cv2.GaussianBlur(sv[y0-9:y0-1, x0:x1].mean(0, keepdims=True) - z[:1], (41, 1), 0)
z += topo * np.clip(1 - np.arange(y1-y0) / 90, 0, 1)[:, None, None]   # encontra a cor de cima aos poucos
rng = np.random.default_rng(1)
f[y0:y1, x0:x1] = np.clip(z + rng.normal(0, .8, z.shape), 0, 255)
# laterais: some com a sombra e o reflexo dos dedos, ligando o metal de cima ao de baixo
for c0, c1, l0, l1 in [(W-21, W, 655, 1150), (0, 12, 350, 1150)]:
    v = np.linspace(0, 1, l1-l0)[:, None, None]
    z = f[l0-20:l0, c0:c1].astype(np.float32).mean(0)[None] * (1-v) + f[l1:l1+12, c0:c1].astype(np.float32).mean(0)[None] * v
    f[l0:l1, c0:c1] = np.clip(z + rng.normal(0, .8, z.shape), 0, 255)
# máscara com cantos redondos
S = 4; k = np.zeros((H*S, W*S), np.uint8); a, b, c, r = M*S, (W-M)*S, (H-M)*S, R*S
cv2.rectangle(k, (a+r, a), (b-r, c), 255, -1); cv2.rectangle(k, (a, a+r), (b, c-r), 255, -1)
for X in (a+r, b-r):
    for Y in (a+r, c-r): cv2.circle(k, (X, Y), r, 255, -1)
k = cv2.GaussianBlur(cv2.resize(k, (W, H), interpolation=cv2.INTER_AREA), (0, 0), .8)
cv2.imwrite("seminovo-17-pro-max-azul-recorte.png", np.dstack([f, k]))
