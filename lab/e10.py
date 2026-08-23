import cv2
import numpy as np

# Read the input image
img = cv2.imread("ex10.jpg")

# Check whether image is loaded successfully
if img is None:
    print("Error: ex10.jpg not found!")
    exit()

# Get image dimensions
height, width = img.shape[:2]

# Amount of movement
# Positive tx -> move right
# Negative tx -> move left
# Positive ty -> move down
# Negative ty -> move up

tx = 100   # Move 100 pixels to the right
ty = 50    # Move 50 pixels downward

# Create translation matrix
M = np.float32([
    [1, 0, tx],
    [0, 1, ty]
])

# Apply translation
translated_image = cv2.warpAffine(
    img,
    M,
    (width, height)
)

# Resize both images for displaying together
display_width = 500
display_height = int(height * display_width / width)

original_display = cv2.resize(
    img,
    (display_width, display_height)
)

translated_display = cv2.resize(
    translated_image,
    (display_width, display_height)
)

# Add labels
cv2.putText(
    original_display,
    "Original Image",
    (10, 30),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 255, 0),
    2
)

cv2.putText(
    translated_display,
    "Translated Image",
    (10, 30),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (0, 255, 0),
    2
)

# Put both images in one frame
result = np.hstack(
    (original_display, translated_display)
)

# Display one frame
cv2.imshow(
    "Experiment 10 - Image Translation",
    result
)

# Save translated image
cv2.imwrite(
    "ex10_translated.jpg",
    translated_image
)

# Save combined result
cv2.imwrite(
    "ex10_result.jpg",
    result
)

print("Image Translation completed successfully!")
print("Image moved 100 pixels to the right and 50 pixels downward.")
print("Translated image saved as: ex10_translated.jpg")
print("Combined result saved as: ex10_result.jpg")

# Wait for key press
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()