from basic import image
import cv2
resize = cv2.resize(image, (400,400))

cv2.imshow("resize image ", resize)
cv2.waitKey(0)