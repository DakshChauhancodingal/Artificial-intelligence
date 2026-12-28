import cv2
image=cv2.imread('IMG20241215121612.jpg')
gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
resized_image=cv2.resize(gray_image,(500,500))
cv2.imshow('Processed Image',resized_image)
cv2.waitKey(0)
if key == ord('s'):
    cv2.imwrite('grayscale_resized_image.jpg',resized_image)
    print("Image saved as grayscale_resized_image.jpg")
else:
    print("Image not saved")
cv2.destroyALLWindows()
print(f" Processed Image dimension:{resized_image.shape}")
