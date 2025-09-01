# Live Sketch Generator with OpenCV

This project transforms real-time webcam video into pencil-like sketches using OpenCV. It's a fun, beginner-friendly project that demonstrates basic image processing techniques and provides an interactive way to create artistic sketches from your webcam feed in real-time.

## System Requirements

- Windows, macOS, or Linux operating system
- Python 3.6 or higher
- Minimum 4GB RAM (8GB recommended for smoother performance)
- Working webcam (built-in or external)
- Sufficient lighting for better sketch quality

## Prerequisites

- Python 3.x installed on your system
- OpenCV library: `pip install opencv-python`
- NumPy (usually included with OpenCV): `pip install numpy`
- A working webcam connected to your computer

## Installation

1. Clone or download this repository:
   ```
   git clone https://github.com/yourusername/OpenCV-Project.git
   cd OpenCV-Project
   ```
   
   Or download and extract the ZIP file manually.

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Project Structure

```
OpenCV-Project/
├── README.md                     # Project documentation
├── LICENSE                       # MIT License file
├── requirements.txt              # Python dependencies
├── live_sketch_generator.py      # Basic sketch generator
├── enhanced_sketch_generator.py  # Enhanced version with additional features
├── advanced_sketch_generator.py  # Advanced version with adjustable parameters
├── run_advanced_sketch.bat       # Batch file for Windows users
└── saved_sketches/               # Folder for saved sketch images (created automatically)
    └── sketch_*.jpg              # Saved sketch images with timestamps
```

## How to Run

### Basic Version
1. Ensure you have all prerequisites installed
2. Run the script: `python live_sketch_generator.py`
3. A window will open showing the live sketch from your webcam
4. Press 'q' to exit the application

### Enhanced Version
1. Run the enhanced script: `python enhanced_sketch_generator.py`
2. Use the following controls:
   - Press 'q' to quit
   - Press 'n' to toggle negative effect
   - Press 's' to toggle side-by-side view (original vs sketch)

### Advanced Version
1. Run the advanced script: `python advanced_sketch_generator.py`
2. Use the following controls:
   - Press 'q' to quit
   - Press 'n' to toggle negative effect
   - Press 's' to toggle side-by-side view (original vs sketch)
   - Press 'p' to save current sketch
   - Press '+' or '-' to adjust blur level
   - Press 'up' or 'down' arrow to adjust edge detection threshold

### For Windows Users
For convenience, Windows users can simply double-click the `run_advanced_sketch.bat` file to start the advanced sketch generator.

## How It Works

The application uses several image processing techniques:

1. **Grayscale Conversion**: Strips color to focus on intensity, making edge detection easier
2. **Gaussian Blur**: Smooths the image to minimize false edges from noise
3. **Canny Edge Detection**: Identifies strong edges (outlines) based on intensity gradients
4. **Inversion**: Flips the binary image so edges appear as dark lines on a light background, mimicking a pencil sketch


Example :


![sketch_20250901_121149](https://github.com/user-attachments/assets/8aef5653-2e27-4c3e-a60f-3c2ed828b62a)






## Tips for Better Results

- Run the application in good lighting conditions for best results
- If the sketch appears too detailed or noisy, try adjusting the Canny thresholds using the arrow keys in the advanced version
- If performance is slow, you can reduce the frame resolution in the code
- For external webcams, you might need to change `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)`
- Experiment with different blur levels using the '+' and '-' keys in the advanced version
- Try the negative effect for a different artistic look

## Troubleshooting

- **Error: No module named 'cv2'**: Make sure you've installed OpenCV using `pip install opencv-python`
- **Error: Could not open camera**: Check if your webcam is properly connected and not being used by another application
- **Performance issues**: Try closing other applications that might be using system resources
- **Keyboard controls not working**: Make sure the sketch window is in focus when pressing the keys

## Available Versions

### 1. Basic Sketch Generator (`live_sketch_generator.py`)
A simple implementation that converts webcam feed to a sketch.

### 2. Enhanced Sketch Generator (`enhanced_sketch_generator.py`)
Includes additional features:
- Toggle between normal and negative sketch effects
- Side-by-side view of original video and sketch
- Improved error handling and user interface

### 3. Advanced Sketch Generator (`advanced_sketch_generator.py`)
Includes all enhanced features plus:
- Adjustable blur level (use '+' and '-' keys)
- Adjustable edge detection thresholds (use up and down arrow keys)
- Save sketches as images (press 'p')
- On-screen parameter display
- Automatically creates a 'saved_sketches' folder for storing images

## Saved Sketches

When using the advanced sketch generator, you can save your sketches by pressing the 'p' key. The images are saved in the `saved_sketches` folder with timestamps in the filename format: `sketch_YYYYMMDD_HHMMSS.jpg`.

To view your saved sketches:
1. Navigate to the `saved_sketches` folder in your project directory
2. Open the JPG files with any image viewer

You can use these saved sketches for:
- Digital art projects
- Social media posts
- Reference for traditional drawing
- Creating unique profile pictures

## Variations and Future Enhancements

You can further enhance the sketch effect by:
- Trying adaptive thresholding instead of simple inversion for different sketch styles
- Adding color filters or artistic effects
- Implementing GUI sliders instead of keyboard controls
- Adding video recording capability
- Implementing additional artistic filters

## Examples

The advanced version allows you to save sketches to the `saved_sketches` folder. Here are some examples of what you can create:

- Basic sketch: A simple pencil-like outline of your webcam feed
- Negative sketch: An inverted version with dark lines on a light background
- Adjusted parameters: Experiment with different blur levels and edge detection thresholds

## Contributing

Contributions are welcome! Here are some ways you can contribute to this project:

- Report bugs and issues
- Add new features or enhancements
- Improve documentation
- Share your creative sketch variations

## License

This project is licensed under the MIT License - see the LICENSE file for details.
