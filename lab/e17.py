import cv2
import numpy as np

# Read the input image
img = cv2.imread("ex17.jpg")

# Check if image is loaded
if img is None:
    print("Error: ex17.jpg not found!")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Sobel Matrix along X-axis
sobel_x = np.array([
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
], dtype=np.float32)

# Apply Sobel X filter
edge_x = cv2.filter2D(
    gray,
    cv2.CV_32F,
    sobel_x
)

# Convert result to 8-bit image
edge_x = cv2.convertScaleAbs(edge_x)

# Display original image
cv2.imshow("Original Image", img)

# Display grayscale image
cv2.imshow("Grayscale Image", gray)

# Display X-axis Sobel edges
cv2.imshow("Sobel X Edge Detection", edge_x)

# Save the output
cv2.imwrite("ex17_sobel_x.jpg", edge_x)

print("Sobel X Edge Detection completed successfully!")
print("Output saved as: ex17_sobel_x.jpg")

# Wait for a key
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()