import cv2
import numpy as np 
import os


# Files needed (not included in the repo, see README -> Data):
#   ../data/00-puppy.jpg
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
img = cv2.imread(os.path.join(DATA_DIR, '00-puppy.jpg'))
while True :
    cv2.imshow('Puppy',img)
    if cv2.waitKey(1) & 0xFF == 27:
        break
cv2.destroyAllWindows()