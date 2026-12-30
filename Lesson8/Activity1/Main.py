import cv2
import matplotlib.pyplot as plt
image=cv2.imread('image.jpg')
if image is None:
    print("Image not found")
    exit()
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("Rgb panda")
plt.show()

gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(gray_image,cmap='gray')
plt.title("grayscaled panda")
plt.show()
cropped_image=image[50:250,100:400]
cropped_rgb=cv2.cvtColor(cropped_image,cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.title("Cropped panda")
plt.show()