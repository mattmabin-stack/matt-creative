import sys, cv2, numpy as np
from PIL import Image
n=sys.argv[1]
im=cv2.imread(f'/home/user/wpout/flat/{n}.jpg')
m=np.zeros(im.shape[:2],np.uint8)
for k in (1,2):
    a=np.array(Image.open(f'/home/user/wpout/{n}_{k}.webp').getchannel('A'))
    m=np.maximum(m,(a>40).astype(np.uint8)*255)
m=cv2.dilate(m,np.ones((7,7),np.uint8))
out=cv2.inpaint(im,m,9,cv2.INPAINT_TELEA)
cv2.imwrite(f'/home/user/wpout/{n}_base.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,84])
