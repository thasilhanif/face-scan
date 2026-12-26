# Face Capture Demo

A local OpenCV learning exercise that detects faces and lets a user save a face crop from the webcam.

## Features

- Haar-cascade face detection.
- User-triggered local image capture.
- Creates a local FACES directory.

## Getting started

Use Python, a webcam, and a desktop environment with GUI support. From the repository directory:

```bash
python -m pip install opencv-python
python "facelock.py"
```

## Usage

Only capture your own image or images with explicit consent. The script uses s for capture and q for exit. Keep saved images private and delete them when no longer needed.

## Project status

Experimental demo, not a security or identity verification system. The current code can fail before a face is detected because the preview variable may not be initialized.
