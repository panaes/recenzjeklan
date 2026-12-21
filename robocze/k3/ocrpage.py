import os,sys,subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
env=dict(os.environ,OMP_THREAD_LIMIT='1')
def job(p):
    src=f'p300/p-{p:03d}.pgm'
    g=cv2.imread(src,0)
    # C: background normalization
    bg=cv2.morphologyEx(g,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_RECT,(41,41)))
    n=cv2.divide(g,bg,scale=255)
    n=np.clip((n.astype(np.float32)-170)/80*255,0,255).astype('uint8')
    cv2.imwrite(f'ocrc/p{p:03d}.png',n)
    if not os.path.exists(f'ocrc/p{p:03d}.txt'):
        subprocess.run(['tesseract',f'ocrc/p{p:03d}.png',f'ocrc/p{p:03d}','-l','pol','--psm','3'],env=env,capture_output=True)
    b=np.clip((g.astype(np.float32)-150)/95*255,0,255).astype('uint8')
    cv2.imwrite(f'ocrb/p{p:03d}.png',b)
    if not os.path.exists(f'ocrb/p{p:03d}.txt'):
        subprocess.run(['tesseract',f'ocrb/p{p:03d}.png',f'ocrb/p{p:03d}','-l','pol','--psm','3'],env=env,capture_output=True)
a,b=int(sys.argv[1]),int(sys.argv[2])
with ThreadPoolExecutor(2) as ex: list(ex.map(job,range(a,b+1)))
