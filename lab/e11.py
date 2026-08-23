import cv2
import numpy as np

# Read the input image
img = cv2.imread("ex11.jpg")

# Check if image is loaded
if img is None:
    print("Error: ex11.jpg not found!")
    exit()

# Get image dimensions
height, width = img.shape[:2]

# ------------------------------------------------
# Define three points from the original image
# ------------------------------------------------

src_points = np.float32([
    [0, 0],
    [width - 1, 0],
    [0, height - 1]
])

# ------------------------------------------------
# Define three destination points
# These points change the shape of the image
# ------------------------------------------------

dst_points = np.float32([
    [50, 50],
    [width - 100, 80],
    [100, height - 50]
])

# Create the Affine Transformation Matrix
M = cv2.getAffineTransform(src_points, dst_points)

# Apply Affine Transformation
affine_image = cv2.warpAffine(
    img,
    M,
    (width, height)
)

# Display original image
cv2.imshow("Original Image", img)

# Display transformed image
cv2.imshow("Affine Transformed Image", affine_image)

# Save the transformed image
cv2.imwrite("ex11_affine.jpg", affine_image)

print("Affine Transformation completed successfully!")
print("Output saved as: ex11_affine.jpg")

# Wait for key press
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()