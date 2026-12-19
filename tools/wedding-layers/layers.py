import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from rembg import remove, new_session
F = '/home/user/wpout/flat/'
O = '/home/user/wpout/layers/'
import os; os.makedirs(O, exist_ok=True)
gen = new_session('isnet-general-use')
hum = new_session('u2net_human_seg')

def cut(im, box, sess, hard=True, lo=90, k=3):
    W, H = im.size
    b = (int(box[0]*W), int(box[1]*H), int(box[2]*W), int(box[3]*H))
    c = remove(im.crop(b), session=sess)
    a = np.array(c.getchannel('A')).astype(float)
    if hard:
        a = np.clip((a - lo) * k, 0, 255)
    m = Image.new('L', im.size, 0); m.paste(Image.fromarray(a.astype(np.uint8)), b[:2])
    return m

def ell(size, cx, cy, rx, ry):
    W, H = size; m = Image.new('L', size, 0)
    ImageDraw.Draw(m).ellipse([(cx-rx)*W, (cy-ry)*H, (cx+rx)*W, (cy+ry)*H], fill=255); return m

def boxmask(size, boxes):
    W, H = size; m = Image.new('L', size, 0); d = ImageDraw.Draw(m)
    for x0, y0, x1, y1 in boxes: d.rectangle([x0*W, y0*H, x1*W, y1*H], fill=255)
    return m

def white(im, thr=228, sat=28):
    a = np.array(im).astype(int); mn = a.min(2); mx = a.max(2)
    m = ((mn > thr) & (mx - mn < sat)).astype(np.uint8) * 255
    return Image.fromarray(m).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))

def gold(im):
    a = np.array(im).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = ((r > 120) & (r - b > 55) & (g - b > 15) & (r >= g)).astype(np.uint8) * 255
    return Image.fromarray(m).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))

def mul(*ms):
    a = np.ones(np.array(ms[0]).shape)
    for m in ms: a = a * (np.array(m) / 255.0)
    return Image.fromarray((a * 255).astype(np.uint8))

def add(*ms):
    a = np.zeros(np.array(ms[0]).shape)
    for m in ms: a = np.maximum(a, np.array(m))
    return Image.fromarray(a.astype(np.uint8))

def save(im, m, name):
    o = im.convert('RGBA'); o.putalpha(m); o.save(O + name + '.webp', quality=88, method=6)
    print(name, os.path.getsize(O + name + '.webp'))

which = sys.argv[1:]
if 'ad' in which:
    im = Image.open(F + 'ad.jpg').convert('RGB')
    angels = cut(im, (.2, .12, .8, .5), gen, lo=25, k=1.6)
    ovals = add(ell(im.size, .24, .36, .065, .057), ell(im.size, .80, .36, .065, .057))
    save(im, add(angels, ovals), 'ad_1')
    txt = mul(white(im, 232), boxmask(im.size, [(0, 0, 1, .17), (0, .9, 1, 1), (0, 0, .13, 1), (.87, 0, 1, 1)]))
    thick = txt.filter(ImageFilter.MinFilter(15)).filter(ImageFilter.MaxFilter(31))
    txt = Image.fromarray(np.clip(np.array(txt).astype(int) - np.array(thick).astype(int), 0, 255).astype(np.uint8))
    save(im, txt, 'ad_2')
if 'rm' in which:
    im = Image.open(F + 'rm.jpg').convert('RGB')
    couple = cut(im, (.08, .17, .92, .66), hum)
    couple = Image.fromarray(np.clip(np.array(couple).astype(int) - np.array(gold(im).filter(ImageFilter.MaxFilter(5))).astype(int), 0, 255).astype(np.uint8))
    save(im, couple, 'rm_1')
    g = gold(im)
    badge = ell(im.size, .5, .148, .083, .059)
    wt = mul(white(im, 225), boxmask(im.size, [(.27, .24, .73, .47), (.2, 0, .8, .045), (.3, .955, .7, 1)]))
    save(im, add(g, badge, wt), 'rm_2')
if 'g' in which:
    im = Image.open(F + 'g.jpg').convert('RGB')
    shapes = cut(im, (0, 0, 1, 1), gen)
    photos = add(ell(im.size, .71, .35, .17, .115), ell(im.size, .30, .645, .17, .115))
    save(im, mul(shapes, photos), 'g_1')
    big = add(ell(im.size, .71, .35, .19, .13), ell(im.size, .30, .645, .19, .13))
    rest = np.clip(np.array(shapes).astype(int) - np.array(big).astype(int), 0, 255).astype(np.uint8)
    txt = mul(white(im, 238, 40), boxmask(im.size, [(.2, .03, .8, .09), (.2, .84, .8, .92)]))
    sq = boxmask(im.size, [(.75, .77, .9, .83)])
    save(im, add(Image.fromarray(rest), txt, mul(sq, Image.new('L', im.size, 255))), 'g_2')
