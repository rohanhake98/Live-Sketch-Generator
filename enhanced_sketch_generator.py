import cv2
import numpy as np

def create_sketch(frame, negative=False):
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur to reduce noise
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Detect edges using Canny
    edges = cv2.Canny(blurred, 60, 90)  # Adjust thresholds for sensitivity
    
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
    
    # Default mode is normal sketch
    negative_mode = False
    show_side_by_side = True
    
    print("\nLive Sketch Generator Controls:")
    print("Press 'q' to quit")
    print("Press 'n' to toggle negative effect")
    print("Press 's' to toggle side-by-side view")
    
    while True:
        ret, frame = cap.read()  # Read frame
        if not ret:
            print("Error: Failed to capture image")
            break
        
        # Create sketch
        sketch_frame = create_sketch(frame, negative=negative_mode)
        
        # Convert sketch to 3-channel for concatenation
        sketch_colored = cv2.cvtColor(sketch_frame, cv2.COLOR_GRAY2BGR)
        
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
            window_name = 'Original vs Sketch'
        else:
            display_frame = sketch_frame
            window_name = 'Live Sketch Generator'
        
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
    
    # Release resources
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()