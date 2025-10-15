from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as f:
    requirements = f.read().splitlines()

setup(
    name="diabetic-retinopathy-detection",
    version="0.1.0",
    author="Diabetic Retinopathy Detection Team",
    author_email="your.email@example.com",
    description="A system for detecting and classifying diabetic retinopathy from retinal images",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/diabetic-retinopathy-detection",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "dr-detection=main:main",
        ],
    },
)