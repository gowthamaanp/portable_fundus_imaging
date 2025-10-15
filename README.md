# Diabetic Retinopathy Detection System

An advanced system for detecting and classifying diabetic retinopathy from retinal images, combining hardware (Open Indirect Ophthalmoscope - OIO) and machine learning approaches.

## Overview

This project provides a complete solution for diabetic retinopathy screening and diagnosis:

1. **Hardware Component**: Open Indirect Ophthalmoscope (OIO/OWL) - an ultra low-cost device for retinal imaging
2. **Image Processing Pipeline**: Tools for preprocessing and enhancing retinal images
3. **Machine Learning Models**: Several classification approaches for diabetic retinopathy detection
   - EfficientNetB3-based classification
   - Multiple machine learning methods comparison

## Project Structure

```
├── data/                  # Image datasets and captured retinal images
│   ├── captured_images/   # Retinal images captured by the device
│   └── sample_images/     # Sample images for testing
├── docs/                  # Project documentation
│   ├── hardware_readme.md # Original hardware documentation
│   ├── setup_guide.md     # Detailed setup instructions
│   └── project_documentation.md # Detailed project documentation
├── notebooks/             # Jupyter notebooks for analysis and model development
│   ├── 01_image_preprocessing.ipynb
│   ├── 02_multi_methods_comparison.ipynb
│   └── 03_efficientnetb3_model.ipynb
├── scripts/               # Utility scripts for setup and maintenance
│   ├── setup_environment.sh
│   ├── update_repo.sh
│   └── start_file_server.sh
├── src/                   # Source code organized by component
│   ├── analysis/          # Image analysis and grading
│   │   └── theia_analysis.py
│   ├── core/              # Core application functionality
│   │   ├── fundus_app.py  # Main camera application
│   │   └── process_manager.py
│   ├── hardware/          # Hardware control components
│   │   └── camera_controller.py
│   ├── models/            # ML model implementations
│   │   ├── efficientnet_model.py
│   │   └── multi_method_models.py
│   ├── preprocessing/     # Image preprocessing components
│   │   ├── feature_extractor.py
│   │   ├── glare_removal.py
│   │   └── image_processor.py
│   ├── utils/             # Utility functions and helpers
│   │   └── notebook_converter.py
│   └── web/               # Web interface components
│       ├── static/        # CSS, JS, and images
│       └── templates/     # HTML templates
├── main.py                # Main application entry point
├── requirements.txt       # Python dependencies
├── setup.py               # Package installation script
└── LICENSE                # MIT License
```

## Requirements

- Python 3.x
- OpenCV
- TensorFlow/Keras
- Flask (for web interface)
- Raspberry Pi with camera (for hardware component)
- See `requirements.txt` for complete dependencies

## Installation

1. Clone this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Follow the hardware setup instructions in `SETUP.md`

## Usage

### Installation

Install the package in development mode:

```bash
pip install -e .
```

### Hardware Component

If using the OIO device:

```bash
# Run from the repository root
python main.py camera
```

This will start the web interface for capturing retinal images.

### Image Analysis

Analyze retinal images using the trained models:

```bash
python main.py analyze --input /path/to/images --model efficientnet
```

### Machine Learning Models

Run the Jupyter notebooks in the `notebooks/` directory to:

1. Preprocess images
2. Train the models
3. Evaluate performance
4. Make predictions on new images

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built upon work at the Srujana Center for Innovation, LV Prasad Eye Institute, Hyderabad, India
- Original OIO device by Ayush Yadav, Ebin Philip, Dhruv Joshi
- Thanks to Tristan Swedish and Devesh Jain for their contributions to the original OIO device
