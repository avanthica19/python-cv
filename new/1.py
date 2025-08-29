import cv2

# Load an image (replace 'sample.jpg' with your image file)
image = cv2.imread('sample.jpg')

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Detect edges
edges = cv2.Canny(gray, 100, 200)

# Save the output
cv2.imwrite('edges_output.jpg', edges)

print("Edge detection completed!")
