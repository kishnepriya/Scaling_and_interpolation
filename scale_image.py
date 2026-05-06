import cv2
import numpy as np


#Reading image
image = cv2.imread('image.jpg')

image_sized = cv2.resize(image, (300,300))
#Resizing image using Linear interpolation
imag_re_linear = cv2.resize(image, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR)
imag_re_cubic = cv2.resize(image, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)


cv2.imshow("resized_nor", image_sized)
cv2.imshow("Linear", imag_re_linear)
cv2.imshow("Cubic", imag_re_cubic)

if (cv2.waitKey()==ord('q')):
    cv2.destroyAllWindows()
        