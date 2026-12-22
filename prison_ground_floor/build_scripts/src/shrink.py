import cv2,glob,os,sys
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1); O='rel/Prison_GroundFloor/textures/'; os.makedirs(O,exist_ok=True)
def f(p):
    n=os.path.basename(p); im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if '_Height' in n: im=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); cv2.imwrite(O+n,im)
    elif n.endswith('png'): cv2.imwrite(O+n,im)
    else:
        q=88 if '_Normal' in n else 84 if '_AO' in n else 92
        if 'BaseColor' in n: 
            import shutil; shutil.copy(p,O+n); return
        cv2.imwrite(O+n,im,[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
with ThreadPoolExecutor(4) as e: list(e.map(f,glob.glob('out/textures/*')))
