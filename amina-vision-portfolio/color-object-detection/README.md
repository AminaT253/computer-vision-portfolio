# Real-Time Color Object Detection
A webcam-based computer vision project using Python, OpenCV and NumPy.

## Method
BGR-to-HSV conversion, color thresholding for red, green and blue, morphological opening with a 5×5 kernel, external contour extraction and area filtering (>300 pixels²). The program draws bounding boxes, displays their center coordinates in pixels, counts objects and shows a combined binary mask.

## Run
```bash
pip install -r requirements.txt
python main.py
```
Connect a webcam and press Q in the image window to exit. HSV thresholds may need adjustment for lighting. Coordinates are 2D pixels, not metric 3D positions.
