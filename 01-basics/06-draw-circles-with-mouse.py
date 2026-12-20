import numpy as np
import cv2


def draw_circle(event,x,y,flags,param):
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(img=img,center=(x,y),radius=100,color=(0,255,0),thickness=-1)
    elif event==cv2.EVENT_RBUTTONDOWN:
        cv2.circle(img=img,center=(x,y),radius=100,color=(255,0,0),thickness=-1)

cv2.namedWindow(winname='My_Image')
cv2.setMouseCallback('My_Image',draw_circle)

img = np.zeros(shape=(512,512,3))
while True :
    cv2.imshow('My_Image',img)
    if cv2.waitKey(20) & 0xFF == 27:
        break
cv2.destroyAllWindows()