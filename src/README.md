# Source Code

This directory contains the source code for the Diabetic Retinopathy Detection System, organized by component.

## Directory Structure

### analysis/

Components for analyzing and grading retinal images.

- `theia_analysis.py`: Analysis module for retinopathy grading

### core/

Core application functionality and central processing components.

- `fundus_app.py`: Main application for the camera interface
- `process_manager.py`: Central process management

### hardware/

Contains components for controlling the fundus camera hardware and capturing retinal images.

- `camera_controller.py`: Camera control class

### models/

Machine learning model implementations for diabetic retinopathy classification.

- `efficientnet_model.py`: Implementation of EfficientNetB3 model
- `multi_method_models.py`: Various ML models for comparison

### preprocessing/

Components for preprocessing retinal images before analysis.

- `image_processor.py`: Image enhancement and standardization
- `feature_extractor.py`: Feature extraction from retinal images
- `glare_removal.py`: Algorithms for removing glare from images
- `preprocessing_pipeline.py`: Complete preprocessing workflow

### utils/

Utility functions and helper modules.

- `notebook_converter.py`: Converts Jupyter notebooks to Python modules

### web/

Web interface components for the camera application.

- `static/`: CSS, JavaScript, and image assets
- `templates/`: HTML templates for the web interface

## Package Structure

The source code is organized as a proper Python package with `__init__.py` files in each directory.

To import modules:

```python
# Import hardware components
from src.hardware import fundus_camera

# Import preprocessing functions
from src.preprocessing import image_processing

# Import utility modules
from src.modules import feature_extraction, glare_removal
```
