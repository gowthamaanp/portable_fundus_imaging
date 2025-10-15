# Notebooks

This directory contains Jupyter notebooks for the machine learning components of the diabetic retinopathy detection system.

## Notebook Structure

### 1. 01_image_preprocessing.ipynb

This notebook implements preprocessing techniques for retinal images, including:

- Cropping to remove black borders
- Circle detection and region of interest extraction
- Color normalization
- Contrast enhancement
- Image resizing and standardization

These preprocessing steps are essential for improving model performance by standardizing input images.

### 2. 02_multi_methods_comparison.ipynb

This notebook compares multiple machine learning approaches for diabetic retinopathy classification:

- Feature extraction techniques
- Traditional machine learning models (Random Forest, SVM, etc.)
- Evaluation metrics and performance comparison
- Ensemble methods

### 3. 03_efficientnetb3_model.ipynb

This notebook implements a deep learning approach using EfficientNetB3 architecture:

- Model architecture and customization
- Data augmentation strategies
- Training process with learning rate scheduling
- Evaluation and performance metrics
- Visualization of results and model interpretability

## Usage

To run these notebooks:

1. Set up your Python environment according to the instructions in SETUP.md
2. Launch Jupyter Notebook or JupyterLab
3. Open the desired notebook
4. Run the cells sequentially

## Data Requirements

These notebooks expect the data to be organized in a structured format:

- Training images divided into class folders (0-4 for different DR severity levels)
- Validation/test sets for performance evaluation

Please refer to the individual notebooks for specific data path configurations.
