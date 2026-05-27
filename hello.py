import cv2
import numpy as np
import colorama
from colorama import Fore, Style

canvas = np.zeros((400,400,3), dtype=np.uint8)

cv2.rectangle(canvas, (50,50), (250,200), (0,255,0), 2)

cv2.circle(canvas, (340,200), 50, (255,0,0), 3)

cv2.line(canvas, (0,300), (640,300), (255,255,0), 2)



cv2.putText(
    canvas,
    "YASH BARFA",                               # text 
    (150, 200),                                 # position
    cv2.FONT_HERSHEY_SCRIPT_COMPLEX,            # font
    1,                                          # font size
    (203, 192, 255),                            # color   
    2                                           # thickness
)
cv2.imshow("Fonts", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()
