import cv2
import numpy as np  # Optional but helpful for image manipulation

def create_sketch(frame):
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur to reduce noise
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Detect edges using Canny
    edges = cv2.Canny(blurred, 60, 90)  # Adjust thresholds for sensitivity
    
    # Invert to get sketch effect (binary inversion)
    sketch = cv2.bitwise_not(edges)  # Or use np.invert(edges) if using NumPy
    
    return sketch

# Open webcam (0 is default camera)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()  # Read frame
    if not ret:
        break
    
    # Apply sketch function
    sketch_frame = create_sketch(frame)
    
    # Display the sketch
    cv2.imshow('Live Sketch Generator', sketch_frame)
    
    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()