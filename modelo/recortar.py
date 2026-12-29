"""Recorta um pacote de fundo branco/liso. Uso: python3 recortar.py captura.jpg pacotes/nome-do-produto.png"""
import sys, cv2, numpy as np
from PIL import Image
im = cv2.imread(sys.argv[1]); bg = im[4, 4].astype(int); d = np.abs(im.astype(int) - bg).max(2); s = im.astype(int); sat = s.max(2) - s.min(2)
c = ((d < 70) if bg.min() > 245 else (d < 14) & (sat < 9)).astype(np.uint8)
_, l = cv2.connectedComponents(cv2.copyMakeBorder(c, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1), connectivity=4)
m = (l != l[0, 0])[1:-1, 1:-1].astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9))); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7)))
_, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
m = cv2.erode(cv2.medianBlur(m * 255, 15) // 255, np.ones((7, 7))); a = (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.3) * 255).astype(np.uint8)
o = Image.fromarray(np.dstack([im[..., ::-1], a])); o.crop(o.getbbox()).save(sys.argv[2])
