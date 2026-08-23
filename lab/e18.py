import cv2
import numpy as np

# Read the input image
img = cv2.imread("ex18.jpg")

# Check if image is loaded
if img is None:
    print("Error: ex18.jpg not found!")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Sobel Matrix along Y-axis
sobel_y = np.array([
    [-1, -2, -1],
    [ 0,  0,  0],
    [ 1,  2,  1]
], dtype=np.float32)

# Apply Sobel Y filter
edge_y = cv2.filter2D(
    gray,
    cv2.CV_32F,
    sobel_y
)

# Convert result to 8-bit image
edge_y = cv2.convertScaleAbs(edge_y)

# Display original image
cv2.imshow("Original Image", img)

# Display grayscale image
cv2.imshow("Grayscale Image", gray)

# Display Y-axis Sobel edges
cv2.imshow("Sobel Y Edge Detection", edge_y)

# Save output
cv2.imwrite("ex18_sobel_y.jpg", edge_y)

print("Sobel Y Edge Detection completed successfully!")
print("Output saved as: ex18_sobel_y.jpg")

# Wait for key press
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()