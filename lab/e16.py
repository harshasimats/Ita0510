import cv2

# Read the input image
img = cv2.imread("ex16.jpg")

# Check if image is loaded
if img is None:
    print("Error: ex16.jpg not found!")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply Gaussian Blur to reduce noise
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Perform Canny Edge Detection
edges = cv2.Canny(
    blur,
    100,
    200
)

# Display original image
cv2.imshow("Original Image", img)

# Display grayscale image
cv2.imshow("Grayscale Image", gray)

# Display Canny edges
cv2.imshow("Canny Edge Detection", edges)

# Save the edge-detected image
cv2.imwrite(
    "ex16_canny.jpg",
    edges
)

print("Canny Edge Detection completed successfully!")
print("Output saved as: ex16_canny.jpg")

# Wait for a key press
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()