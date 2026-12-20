# Computer Vision Practices

My practice notebooks and scripts from the Udemy course
[**Python for Computer Vision with OpenCV and Deep Learning**](https://www.udemy.com/course/python-for-computer-vision-with-opencv-and-deep-learning/)
by Jose Portilla and Pierian Training. They cover OpenCV fundamentals, image
processing, object detection, object tracking and deep learning with Keras.

## Contents

### 01 — Basics
| # | Topic |
|---|-------|
| 01 | [NumPy basics](01-basics/01-numpy-basics.ipynb) |
| 02 | [Working with images using PIL](01-basics/02-images-with-pil.ipynb) |
| 03 | [Opening, resizing and saving images with OpenCV](01-basics/03-opening-images-with-opencv.ipynb) |
| 04 | [Showing an image in an OpenCV window](01-basics/04-show-image-window.py) (script) |
| 05 | [Drawing shapes and text on images](01-basics/05-drawing-on-images.ipynb) |
| 06 | [Drawing circles with the mouse](01-basics/06-draw-circles-with-mouse.py) (script) |
| 07 | [Drawing rectangles with the mouse](01-basics/07-draw-rectangles-with-mouse.py) (script) |

### 02 — Image Processing
| # | Topic |
|---|-------|
| 01 | [Color spaces](02-image-processing/01-color-spaces.ipynb) |
| 02 | [Blending images](02-image-processing/02-blending-images.ipynb) |
| 03 | [Masking and bitwise operations](02-image-processing/03-masking-and-bitwise-ops.ipynb) |
| 04 | [Thresholding](02-image-processing/04-thresholding.ipynb) |
| 05 | [Blurring and smoothing](02-image-processing/05-blurring-and-smoothing.ipynb) |
| 06 | [Morphological operators](02-image-processing/06-morphological-operators.ipynb) |
| 07 | [Gradients (Sobel, Laplacian)](02-image-processing/07-gradients.ipynb) |
| 08 | [Histograms and histogram equalization](02-image-processing/08-histograms.ipynb) |

### 03 — Video
| # | Topic |
|---|-------|
| 01 | [Reading video files](03-video/01-reading-video-files.ipynb) |
| 02 | [Drawing on live webcam video](03-video/02-drawing-on-live-video.ipynb) |

### 04 — Object Detection
| # | Topic |
|---|-------|
| 01 | [Template matching](04-object-detection/01-template-matching.ipynb) |
| 02 | [Corner detection (Harris, Shi-Tomasi)](04-object-detection/02-corner-detection.ipynb) |
| 03 | [Edge detection (Canny)](04-object-detection/03-edge-detection.ipynb) |
| 04 | [Grid detection](04-object-detection/04-grid-detection.ipynb) |
| 05 | [Contour detection](04-object-detection/05-contour-detection.ipynb) |
| 06 | [Feature matching (ORB, SIFT, FLANN)](04-object-detection/06-feature-matching.ipynb) |
| 07 | [Watershed algorithm](04-object-detection/07-watershed-algorithm.ipynb) |
| 08 | [Custom seeded watershed segmentation](04-object-detection/08-custom-watershed-segmentation.ipynb) |
| 09 | [Face detection with Haar cascades](04-object-detection/09-face-detection.ipynb) |
| 10 | [Project: license plate blurring](04-object-detection/10-license-plate-blurring-project.ipynb) |

### 05 — Object Tracking
| # | Topic |
|---|-------|
| 01 | [Optical flow (Lucas-Kanade, Farneback)](05-object-tracking/01-optical-flow.ipynb) |
| 02 | [OpenCV tracking API](05-object-tracking/02-tracking-api.ipynb) |
| 03 | [MeanShift and CamShift](05-object-tracking/03-meanshift-and-camshift.ipynb) |

### 06 — Deep Learning
| # | Topic |
|---|-------|
| 01 | [Keras basics — bank note authentication](06-deep-learning/01-keras-basics-bank-notes.ipynb) |
| 02 | [CNN on MNIST](06-deep-learning/02-mnist-cnn.ipynb) |
| 03 | [CNN on CIFAR-10](06-deep-learning/03-cifar10-cnn.ipynb) |
| 04 | [Cats vs. dogs image classifier](06-deep-learning/04-cats-vs-dogs-cnn.ipynb) |

### 07 — Capstone
- [Finger counter](07-capstone/finger-counter.ipynb): counts raised fingers from a
  webcam feed using background subtraction, contours and convex hulls.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the notebooks from inside their own folders (Jupyter does this by default when
you open a notebook). Some notebooks (video, tracking, capstone) need a webcam.

## Data

The images, videos and other files used in the notebooks are **not included** in
this repo, because they belong to the course materials. The first code cell of
each notebook lists the exact files it needs.

### Course files (`data/`)
1. Download the course resources from the course page on Udemy.
2. Copy the contents of the course's `DATA` folder into a folder named `data/` at
   the repo root:

```
Practises/
├── data/
│   ├── 00-puppy.jpg
│   ├── sammy.jpg
│   ├── haarcascades/
│   └── ...
├── 01-basics/
├── 02-image-processing/
└── ...
```

Notebooks read these files with relative paths like `../data/sammy.jpg`.

> The Haar cascade XML files also ship with OpenCV itself. If you don't have the
> course files, you can find them in `cv2.data.haarcascades`.

### Cats vs. dogs dataset (`CATS_DOGS/`)
`06-deep-learning/04-cats-vs-dogs-cnn.ipynb` needs the `CATS_DOGS` dataset. Place
it at the repo root with this layout:

```
CATS_DOGS/
├── train/
│   ├── CAT/
│   └── DOG/
└── test/
    ├── CAT/
    └── DOG/
```

It is included in the course resources. The images originally come from the
[Kaggle Dogs vs. Cats](https://www.kaggle.com/c/dogs-vs-cats) dataset.

## Notes
- The license plate project template
  (`04-object-detection/10-license-plate-blurring-project.ipynb`) is from the
  course materials (© Pierian Data). The solutions are my own.
- Trained model files (`*.h5`, `*.keras`) are not committed.
