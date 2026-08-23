import cv2
import numpy as np

# Read the input image
img = cv2.imread("ex12.jpg")

if img is None:
    print("Error: ex12.jpg not found!")
    exit()

height, width = img.shape[:2]


src_points = np.float32([
    [50, 50],                 # Top-left
    [width - 50, 50],         # Top-right
    [width - 50, height - 50],# Bottom-right
    [50, height - 50]         # Bottom-left
])



dst_points = np.float32([
    [0, 0],
    [width - 1, 0],
    [width - 1, height - 1],
    [0, height - 1]
])

M = cv2.getPerspectiveTransform(
    src_points,
    dst_points
)

perspective_image = cv2.warpPerspective(
    img,
    M,
    (width, height)
)

cv2.imshow("Original Image", img)

cv2.imshow("Perspective Transformed Image", perspective_image)

cv2.imwrite(
    "ex12_perspective.jpg",
    perspective_image
)

print("Perspective Transformation completed successfully!")
print("Output saved as: ex12_perspective.jpg")

# Wait for a key press
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()