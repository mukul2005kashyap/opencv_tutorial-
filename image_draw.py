import cv2

image = cv2.imread('img_processing_demo.jpg')

if image is None:
    print("oops your umage is not working ")

else:
    pt1=(150,200)
    pt2= (450,550)
    thikness= 3
    color = (0,255,0)

    cv2.line(image , pt1 ,pt2 , color , thikness )

    cv2.imshow("line draw" , image )
    cv2.waitKey(0)