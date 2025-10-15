# Setup Guide

This guide provides detailed instructions for setting up both the hardware (OIO device) and software components of the Diabetic Retinopathy Detection System.

## Hardware Setup (OIO/OWL Device)

### Components Required

- Raspberry Pi (v2B or 3B recommended)
- Raspberry Pi Camera with M12 mount
- LEDs for illumination
- GPIO controller components
- 3D printed enclosure (design files available at [hackaday page](https://hackaday.io/project/11943-open-indirect-ophthalmoscope))
- Power supply

### Assembly Instructions

1. Assemble the 3D printed components according to the design files
2. Connect the Raspberry Pi Camera to the DSI port
3. Wire the LEDs to the GPIO pins (refer to pin mapping in code)
4. Power the system with an appropriate power supply

### Software Installation on Raspberry Pi

1. Install Raspberry Pi OS (formerly Raspbian)
2. Clone this repository into the `/home/pi/` directory:

   ```bash
   cd /home/pi
   git clone https://github.com/yourusername/diabetic-retinopathy-detection.git openDR
   cd openDR
   ```

3. Run the installation script:

   ```bash
   ./install.sh
   ```

4. Start the application:
   ```bash
   python fundus.py
   ```

## Machine Learning Environment Setup

### Prerequisites

- Python 3.7+
- CUDA-compatible GPU (recommended for training)
- Anaconda or virtualenv (recommended)

### Environment Creation

1. Create a new conda environment:

   ```bash
   conda create -n dr_detection python=3.7
   conda activate dr_detection
   ```

2. Install required packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Set up Jupyter:
   ```bash
   python -m ipykernel install --user --name=dr_detection --display-name="Python (DR Detection)"
   jupyter notebook
   ```

### Data Preparation

1. Place your retinal image dataset in a structured format:

   ```
   data/
   ├── train/
   │   ├── 0/  # No DR
   │   ├── 1/  # Mild DR
   │   ├── 2/  # Moderate DR
   │   ├── 3/  # Severe DR
   │   └── 4/  # Proliferative DR
   └── test/
       └── ...
   ```

2. Run the preprocessing notebook:
   ```
   Code/aptos-eye-preprocessing-in-diabetic-retinopathy.ipynb
   ```

### Model Training

1. Open and run the model training notebooks:

   ```
   Code/diabetic-retinopathy-multi-methods.ipynb
   Code/efficientnetb3.ipynb
   ```

2. Follow the instructions within the notebooks for training and evaluation

## Troubleshooting

### Common Issues

1. **Camera not detected**

   - Ensure the camera ribbon cable is properly connected
   - Enable the camera interface with `sudo raspi-config`

2. **GPIO control failures**

   - Check wiring connections
   - Ensure proper permissions with `sudo usermod -a -G gpio pi`

3. **Model training errors**
   - Verify CUDA installation if using GPU
   - Check for sufficient memory for batch size
   - Reduce image resolution if memory issues persist

### Support

For additional help, please open an issue on the GitHub repository with detailed information about your problem.
