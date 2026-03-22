import cv2

# loading image 
image = cv2.imread('img_processing_demo.jpg')

if image is not None:
    print("image loaded successfully")

else:
    print("image not loaded")


# display image ::

cv2.imshow("show", image)
cv2.waitKey(0)

# save image 

cv2.imwrite("output.jpg",image)

# shape /dimensions::

h,w,c= image.shape
print(f"height ={h} , weight={w} , cc ={c}")