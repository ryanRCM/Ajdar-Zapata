"""Splits the cover art into the name (AJDAR ZAPATA) and the rest, so the slogan has a line of its own between them
(Ryan, 21 Dec 2026 18:33). After comp.py and white.py: menu/alt/<red|white>-art.webp -> <red|white>-name.webp, <red|white>-rest.webp"""
import cv2, numpy as np, os
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../menu/alt/')
S, PAD = 2, 60
C = cv2.imread(M + 'cover.png').astype(int); r = ((C[..., 2] > 120) & (C[..., 2] - C[..., 0] > 90)).astype(np.uint8); r[285:] = 0; r[:76] = 0
r[:, :92] = 0; r[:, 970:] = 0
n, l, st, _ = cv2.connectedComponentsWithStats(r)
keep = np.isin(l, [i for i in range(1, n) if st[i, 4] > 1800 and st[i, 1] < 215 and st[i, 3] > 60]).astype(np.uint8) * 255
hat = np.zeros_like(keep); cv2.fillPoly(hat, [np.array([(369,270),(371,250),(379,232),(391,215),(410,196),(435,177),(460,165),(485,156),(510,152),(535,151),(560,155),(582,161),(602,171),(615,184),(624,200),(627,220),(625,400),(369,400)], np.int32)], 255)
keep[hat > 0] = 0
for t in ('red', 'white'):
    a = np.asarray(Image.open(M + t + '-art.webp').convert('RGBA')).copy()
    m = cv2.copyMakeBorder(cv2.resize(cv2.dilate(keep, np.ones((7, 7))), None, fx=S, fy=S, interpolation=cv2.INTER_LINEAR), 0, 0, PAD * S, PAD * S, cv2.BORDER_CONSTANT)[74 * S:1326 * S]
    h = cv2.copyMakeBorder(cv2.resize(hat, None, fx=S, fy=S, interpolation=cv2.INTER_LINEAR), 0, 0, PAD * S, PAD * S, cv2.BORDER_CONSTANT)[74 * S:1326 * S]
    gone = np.where(h > 127, 0, m)
    m = np.where(cv2.dilate(h, np.ones((9, 9))) > 60, 0, m)   # no hairline of the hat left on the name
    name, rest = a.copy(), a.copy()
    name[..., 3] = (name[..., 3].astype(int) * m // 255).astype(np.uint8); rest[..., 3] = (rest[..., 3].astype(int) * (255 - gone) // 255).astype(np.uint8)
    Image.fromarray(name[:460]).save(M + t + '-name.webp', quality=93, method=5); Image.fromarray(rest).save(M + t + '-rest.webp', quality=93, method=5)
