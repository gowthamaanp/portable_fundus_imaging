# Data Directory

This directory contains datasets and captured images for the Diabetic Retinopathy Detection System.

## Structure

- `captured_images/`: Images captured using the OIO/OWL device
- `datasets/` (optional): External datasets used for training and validation

## Dataset Organization

For training and testing machine learning models, datasets should be organized in the following structure:

```
datasets/
├── train/
│   ├── 0/  # No DR
│   ├── 1/  # Mild DR
│   ├── 2/  # Moderate DR
│   ├── 3/  # Severe DR
│   └── 4/  # Proliferative DR
└── test/
    └── ...  # Same structure as train
```

## Image Naming Convention

For images captured by the OIO device:

- Format: `MR_[number]_[session]_[image].jpg`
- Example: `MR_12345_1_2.jpg` (MR number 12345, session 1, image 2)

## Privacy Notice

This directory may contain medical images. Ensure that:

1. All images are properly de-identified before pushing to GitHub
2. You have appropriate permissions to use and share these images
3. No protected health information (PHI) is included in image metadata
