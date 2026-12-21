# Builds hero/ images and video sprite strips for reel v8 from Matt's originals.
import subprocess, os, glob
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
L = "/mnt/user-data/uploads/portfolio 2026 Folder/Links/"
U = "/mnt/user-data/uploads/_FREELANCE/"
O = "hero/"
def still(src, name, w=1600):
    i = Image.open(src); i.draft('RGB', (w, w)); i = i.convert('RGB')
    i.thumbnail((w, w * 2), Image.LANCZOS); i.save(O + name + '.jpg', quality=88)
for k in ['0', '011', '028', '05', '029']:
    still(L + f'ROAD_TO_PARIS_2024_PROSPOSAL_DOC_v1_{k}.jpg', 'oly' + k)
for k in ['01', '10', '15']:
    still(L + f'TMC_Interactive_PDF_v1_0_Page_{k}.jpg', 'tmc' + k)
still(L + 'New_poster-02.jpg', 'roche02'); still(L + 'New_poster-05.jpg', 'roche05')
def pdf(src, pages, pre, w=1600):
    for p in pages:
        subprocess.run(['pdftoppm', '-f', str(p), '-l', str(p), '-singlefile', '-scale-to-x', str(w), '-scale-to-y', '-1', '-jpeg', '-jpegopt', 'quality=88', src, O + f'{pre}{p:02d}'], check=True)
pdf(L + 'NMG PROPOSAL - FIFA WORLD CUP 2026_v1_0.pdf', [1, 8, 12, 14], 'fifa')
pdf(L + 'Blue_Lux_Brand_Guidelines_v1_1.pdf', [1, 4, 5, 8], 'blue')
pdf(L + 'Metro_Bank_Private_Banking_Has_Evolved_v2_4.pdf', [1, 5, 20], 'metro')
# video sprites: 24 frames at 15 fps, stacked vertically (landscape) or side by side (portrait)
V = [('optime', U + '2025/OPTIME 2/RENDER/OptimeVideo_Sept2025_VIDEO_v_1_1.mp4', 29, 'v'),
     ('lodresso', U + '2026/ES x Lodresso/43 INCH SCREEN/ES_x_Lodresso_43_Inch_Main_ Screen_v1_1.mp4', 8.6, 'v'),
     ('spacepole', U + '2025/ERG SOLUTIONS/VIDEO/RENDER/Space_Pole_Video_v2_4.mp4', 53.5, 'h'),
     ('cinema', U + '2026/Ergonomic_Solutions_Company/ES CINEMA/Cinema_Kiosk_Asset_v1_1.mp4', 2.0, 'h')]
for name, src, ss, d in V:
    sc = 'scale=960:540' if d == 'v' else 'scale=540:960'
    tile = 'tile=1x24' if d == 'v' else 'tile=24x1'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-i', src, '-vf', f'fps=15,{sc}:flags=lanczos,{tile}', '-frames:v', '1', '-q:v', '3', O + f'seq_{name}.jpg'], check=True)
print(sorted(os.listdir(O)))
