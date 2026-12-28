import cv2
image=cv2.imread('IMG20241215103419.jpg')
cv2.namedWindow('Loaded Image',cv2.WINDOW_NORMAL)
cv2.resizeWindow('Loaded Image',500,500)
cv2.imshow('Loaded Image',image)
cv2.waitKey(0)
cv2.destroyALLWindows()
print(f"Image dimension:{image.shape}")