import cv2
import numpy as np

# ------------------------------------------------
# Read the input image
# ------------------------------------------------
img = cv2.imread("ex3.jpg")

if img is None:
    print("Error: ex3.jpg not found!")
    exit()

# Get image dimensions
height, width = img.shape[:2]

# ------------------------------------------------
# Four corresponding points in the original image
# ------------------------------------------------
src_points = np.float32([
    [50, 50],                   # Top-left
    [width - 50, 50],           # Top-right
    [width - 50, height - 50],  # Bottom-right
    [50, height - 50]           # Bottom-left
])

# ------------------------------------------------
# Corresponding destination points
# ------------------------------------------------
dst_points = np.float32([
    [0, 0],
    [width - 1, 0],
    [width - 1, height - 1],
    [0, height - 1]
])

# ------------------------------------------------
# Direct Linear Transformation (DLT)
# ------------------------------------------------

A = []

for (x, y), (u, v) in zip(src_points, dst_points):

    A.append([
        -x, -y, -1,
        0, 0, 0,
        u * x, u * y, u
    ])

    A.append([
        0, 0, 0,
        -x, -y, -1,
        v * x, v * y, v
    ])

A = np.array(A)

# ------------------------------------------------
# Singular Value Decomposition
# ------------------------------------------------
U, S, Vt = np.linalg.svd(A)

# Last row of Vt gives the solution
h = Vt[-1]

# Convert into 3 x 3 Homography matrix
H = h.reshape(3, 3)

# Normalize the matrix
H = H / H[2, 2]

# ------------------------------------------------
# Display DLT Homography Matrix
# ------------------------------------------------
print("\nDLT Homography Matrix:")
print(H)

# ------------------------------------------------
# Apply transformation
# ------------------------------------------------
transformed_image = cv2.warpPerspective(
    img,
    H,
    (width, height)
)

# ------------------------------------------------
# Display images
# ------------------------------------------------
cv2.imshow("Original Image", img)

cv2.imshow(
    "DLT Transformed Image",
    transformed_image
)

# ------------------------------------------------
# Save output
# ------------------------------------------------
cv2.imwrite(
    "ex15_dlt.jpg",
    transformed_image
)

print("\nDLT Transformation completed successfully!")
print("Output saved as: ex15_dlt.jpg")

# Wait for key
cv2.waitKey(0)

# Close windows
cv2.destroyAllWindows()