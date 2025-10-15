#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Main entry point for the Diabetic Retinopathy Detection System.
This script provides a unified interface for both hardware control and analysis.
"""

import os
import sys
import argparse

def main():
    """Main function to run the Diabetic Retinopathy Detection System."""
    parser = argparse.ArgumentParser(description='Diabetic Retinopathy Detection System')
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # Hardware camera control
    camera_parser = subparsers.add_parser('camera', help='Start the fundus camera interface')
    camera_parser.add_argument('--port', type=int, default=5000, help='Port for web interface')
    
    # Analysis command
    analysis_parser = subparsers.add_parser('analyze', help='Analyze retinal images')
    analysis_parser.add_argument('--input', type=str, required=True, help='Input image or directory')
    analysis_parser.add_argument('--model', type=str, default='efficientnet', 
                               help='Model to use (efficientnet, ensemble, etc.)')
    
    # Process arguments
    args = parser.parse_args()
    
    if args.command == 'camera':
        print(f"Starting camera interface on port {args.port}...")
        try:
            from src.core import fundus_app
            # Run the fundus camera application
            fundus_app.run(port=args.port)
        except ImportError as e:
            print(f"Error: {e}")
            print("Hardware components may not be available on this system.")
            
    elif args.command == 'analyze':
        print(f"Analyzing images in {args.input} using {args.model} model...")
        try:
            # Import analysis modules
            from src.preprocessing import image_processor
            from src.analysis import theia_analysis
            
            if args.model.lower() == 'efficientnet':
                from src.models import efficientnet_model
                model = efficientnet_model
            elif args.model.lower() == 'ensemble':
                from src.models import multi_method_models
                model = multi_method_models
            else:
                print(f"Unknown model: {args.model}")
                print("Available models: efficientnet, ensemble")
                return
                
            # Process the input images
            if os.path.isdir(args.input):
                images = [os.path.join(args.input, f) for f in os.listdir(args.input) 
                         if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            else:
                images = [args.input]
                
            print(f"Found {len(images)} images to analyze")
            
            # Implement analysis logic here
            print("Analysis complete. (Note: Implementation needed)")
        except ImportError as e:
            print(f"Error: {e}")
            print("Required analysis components not available.")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()