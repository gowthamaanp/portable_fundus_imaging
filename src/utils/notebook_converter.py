"""
Utility module to convert Jupyter notebooks to Python modules.

This script extracts Python code cells from Jupyter notebooks in the notebooks directory
and creates corresponding Python modules in the src/models directory.
"""

import json
import os
import re
import sys

def extract_python_code(notebook_path):
    """
    Extract Python code from a Jupyter notebook.
    
    Args:
        notebook_path (str): Path to the notebook file
        
    Returns:
        str: Extracted Python code
    """
    with open(notebook_path, 'r', encoding='utf-8') as f:
        notebook = json.load(f)
    
    code_cells = [cell for cell in notebook['cells'] if cell['cell_type'] == 'code']
    
    python_code = []
    for cell in code_cells:
        if 'source' in cell and cell['source']:
            code = ''.join(cell['source'])
            # Skip cells that are just for visualization or display
            if not any(skip_pattern in code.lower() for skip_pattern in 
                      ['plt.show()', 'display(', 'fig,', 'plt.figure']):
                python_code.append(code)
    
    return '\n\n'.join(python_code)

def create_python_module(notebook_path, output_path):
    """
    Create a Python module from a Jupyter notebook.
    
    Args:
        notebook_path (str): Path to the notebook file
        output_path (str): Path to save the Python module
    """
    code = extract_python_code(notebook_path)
    
    # Add module docstring
    notebook_name = os.path.basename(notebook_path).replace('.ipynb', '')
    docstring = f'"""\n{notebook_name.replace("_", " ").title()}\n\nAuto-generated from {notebook_name}.ipynb\n"""\n\n'
    
    # Add imports
    imports = "import numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\n"
    imports += "from sklearn.metrics import accuracy_score, confusion_matrix, f1_score\n\n"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(docstring + imports + code)

def convert_notebooks():
    """Convert all notebooks in the notebooks directory to Python modules."""
    notebooks_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'notebooks')
    models_dir = os.path.join(os.path.dirname(__file__), 'models')
    
    # Ensure models directory exists
    os.makedirs(models_dir, exist_ok=True)
    
    for filename in os.listdir(notebooks_dir):
        if filename.endswith('.ipynb') and not filename.startswith('.'):
            notebook_path = os.path.join(notebooks_dir, filename)
            module_name = filename.replace('.ipynb', '.py')
            
            # Map notebooks to appropriate module names
            if '01_image' in filename:
                output_path = os.path.join(os.path.dirname(__file__), 'preprocessing', 'preprocessing_pipeline.py')
            elif '02_multi' in filename:
                output_path = os.path.join(models_dir, 'multi_method_models.py')
            elif '03_efficient' in filename:
                output_path = os.path.join(models_dir, 'efficientnet_model.py')
            else:
                output_path = os.path.join(models_dir, module_name)
            
            print(f"Converting {filename} to {output_path}")
            create_python_module(notebook_path, output_path)

if __name__ == "__main__":
    convert_notebooks()