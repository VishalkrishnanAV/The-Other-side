"""wall bays (W, single panels) and wear masks (K)"""
import glob; from t_pack import *; import numpy as np
for f in sorted(glob.glob(P+'*/WallBays/*_BC.png')):
    b=f[:-7]; nm=b.split('/')[-1]; J=lambda q:[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]
    cv2.imwrite(f'{OUT}T_{nm}_BaseColor.jpg',cv2.imread(f),J(95)); a=cv2.imread(b+'_N_DX.png'); a[...,1]=255-a[...,1]; cv2.imwrite(f'{OUT}T_{nm}_Normal.jpg',a,J(95)); o=cv2.imread(b+'_ORM.png'); cv2.imwrite(f'{OUT}T_{nm}_Roughness.jpg',o[...,1],J(92)); cv2.imwrite(f'{OUT}T_{nm}_AO.jpg',o[...,2],J(92)); h=cv2.imread(b+'_H16.png',-1); cv2.imwrite(f'{OUT}T_{nm}_Height.png',cv2.resize(h,(512,512),interpolation=cv2.INTER_AREA))
for f in sorted(glob.glob(P+'*/Masks/*.png')): cv2.imwrite(OUT+'T_'+f.split('/')[-1][:-4]+'_Mask.png',cv2.imread(f,0))

# ratio maps: what each bay does to its own mean paint colour, so it can sit on any wing's palette
for f in sorted(glob.glob(P+'*/WallBays/*_BC.png')):
    nm=f[:-7].split('/')[-1]; a=(cv2.imread(f).astype(np.float32)/255)**2.2; n=a.shape[0]; z=(1-(np.arange(n)+.5)/n)*3; R=np.ones_like(a)
    for lo,hi in((1.21,3.),(0,1.13)): k=(z>=lo)&(z<=hi); R[k]=a[k]/np.median(a[k].reshape(-1,3),0)
    R=np.clip(R,.25,1.9); g=R.mean(2,keepdims=True); R=g+(R-g)*.6; fade=np.clip((np.abs(z-1.17)-.03)/.04,0,1)[:,None,None]; R=1+(R-1)*fade; cv2.imwrite(f'{OUT}T_{nm}_Ratio.jpg',np.clip(R*127.5,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
