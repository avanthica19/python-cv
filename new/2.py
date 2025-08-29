import cv2

# Load an image
image = cv2.imread('sample.jpg')

# Apply Gaussian Blur
blur = cv2.GaussianBlur(image, (15, 15), 0)

cv2.imwrite('blur_output.jpg', blur)

print("Image blurred successfully!")
