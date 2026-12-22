import cv2,glob,numpy as np,sys
F=[f for k in sys.argv[1:] for f in glob.glob(f'/home/user/w/r/CAM_{k}_*.jpg') if 'open' not in f]
T=[cv2.resize(cv2.imread(f),(800,450)) for f in F]
if len(T)%2:T.append(T[0]*0)
cv2.imwrite('/home/user/w/p.jpg',np.vstack([np.hstack(T[i:i+2]) for i in range(0,len(T),2)]))
