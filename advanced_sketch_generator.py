import cv2
import numpy as np
import os
from datetime import datetime

def create_sketch(frame, blur_level=5, threshold1=60, threshold2=90, negative=False):
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur to reduce noise (odd numbers only for kernel size)
    blur_level = blur_level if blur_level % 2 == 1 else blur_level + 1
    blurred = cv2.GaussianBlur(gray, (blur_level, blur_level), 0)
    
    # Detect edges using Canny
    edges = cv2.Canny(blurred, threshold1, threshold2)
    
    # Invert to get sketch effect (binary inversion)
    sketch = cv2.bitwise_not(edges)
    
    # Apply negative effect if requested
    if negative:
        sketch = cv2.bitwise_not(sketch)
    
    return sketch

def main():
    # Open webcam (0 is default camera)
    cap = cv2.VideoCapture(0)
    
    # Check if camera opened successfully
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return
    
    # Default parameters
    blur_level = 5
    threshold1 = 60
    threshold2 = 90
    negative_mode = False
    show_side_by_side = True
    
    # Create output directory for saved sketches if it doesn't exist
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saved_sketches")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Print controls
    print("\nAdvanced Sketch Generator Controls:")
    print("Press 'q' to quit")
    print("Press 'n' to toggle negative effect")
    print("Press 's' to toggle side-by-side view")
    print("Press 'p' to save current sketch")
    print("Press '+' or '-' to adjust blur level")
    print("Press 'up' or 'down' arrow to adjust edge detection threshold")
    
    while True:
        ret, frame = cap.read()  # Read frame
        if not ret:
            print("Error: Failed to capture image")
            break
        
        # Create sketch with current parameters
        sketch_frame = create_sketch(
            frame, 
            blur_level=blur_level, 
            threshold1=threshold1, 
            threshold2=threshold2, 
            negative=negative_mode
        )
        
        # Convert sketch to 3-channel for concatenation
        sketch_colored = cv2.cvtColor(sketch_frame, cv2.COLOR_GRAY2BGR)
        
        # Add parameter info to the frame
        info_text = f"Blur: {blur_level} | Threshold: {threshold1},{threshold2} | Negative: {negative_mode}"
        cv2.putText(sketch_colored, info_text, (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Display mode
        if show_side_by_side:
            # Resize if needed to ensure same height
            h1, w1 = frame.shape[:2]
            h2, w2 = sketch_colored.shape[:2]
            
            if h1 != h2:
                # Resize to match heights
                sketch_colored = cv2.resize(sketch_colored, (int(w2 * h1 / h2), h1))
            
            # Concatenate horizontally
            display_frame = cv2.hconcat([frame, sketch_colored])
            window_name = 'Original vs Sketch (Advanced)'
        else:
            display_frame = sketch_colored
            window_name = 'Advanced Sketch Generator'
        
        # Display the result
        cv2.imshow(window_name, display_frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            break
        elif key == ord('n'):
            negative_mode = not negative_mode
            print(f"Negative mode: {'On' if negative_mode else 'Off'}")
        elif key == ord('s'):
            show_side_by_side = not show_side_by_side
            print(f"Side-by-side view: {'On' if show_side_by_side else 'Off'}")
            # Close current window and create new one with appropriate name
            cv2.destroyAllWindows()
        elif key == ord('p'):
            # Save the current sketch
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(output_dir, f"sketch_{timestamp}.jpg")
            cv2.imwrite(filename, sketch_frame)
            print(f"Sketch saved as {filename}")
        elif key == ord('+') or key == ord('='):  # '+' key or '=' (unshifted '+' on most keyboards)
            blur_level = min(blur_level + 2, 21)  # Increase blur (max 21)
            print(f"Blur level: {blur_level}")
        elif key == ord('-') or key == ord('_'):  # '-' key
            blur_level = max(blur_level - 2, 1)  # Decrease blur (min 1)
            print(f"Blur level: {blur_level}")
        elif key == 82:  # Up arrow
            threshold1 = min(threshold1 + 10, 200)
            threshold2 = min(threshold2 + 10, 200)
            print(f"Edge detection thresholds: {threshold1}, {threshold2}")
        elif key == 84:  # Down arrow
            threshold1 = max(threshold1 - 10, 10)
            threshold2 = max(threshold2 - 10, 10)
            print(f"Edge detection thresholds: {threshold1}, {threshold2}")
    
    # Release resources
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()