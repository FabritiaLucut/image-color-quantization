# Image Color Quantization and Dithering

## Project Overview

This academic team project investigates the impact of color reduction on digital image quality and file size using Python.

The project compares Median Cut color quantization with and without Floyd–Steinberg dithering, using visual comparisons and quantitative image quality metrics.

## Project Objectives

- Reduce the number of colors in digital images.
- Compare quantization with and without dithering.
- Evaluate image quality using quantitative metrics.
- Analyze the relationship between image quality and file size.
- Identify the trade-off between visual quality and storage requirements.

## Technologies Used

- Python
- Pillow (PIL)
- NumPy
- Matplotlib
- Scikit-image

## Implemented Methods

### Median Cut

A color quantization algorithm that reduces the number of colors in an image by generating a representative color palette.

### Floyd–Steinberg Dithering

An error diffusion technique used to improve visual color transitions in images with reduced color palettes.

Both processing methods use the same color palette to ensure a consistent comparison.

## Experimental Setup

The experiments were conducted on 11 digital images with different visual characteristics, including landscapes, animals, flowers and objects.

Four color palette sizes were evaluated:

- 256 colors
- 64 colors
- 16 colors
- 8 colors

Each image was processed with and without dithering.

## Evaluation Metrics

- MSE – Mean Squared Error
- PSNR – Peak Signal-to-Noise Ratio
- SSIM – Structural Similarity Index
- File size comparison
- Visual quality comparison

## Experimental Results

The Python application generated:

- 88 processed images
- 11 visual comparisons
- 11 sets of comparative charts
- 44 individual metric charts

The experimental results showed that:

- Reducing the number of colors decreases file size but may reduce image quality.
- Smaller color palettes generally result in higher MSE and lower PSNR and SSIM values.
- Floyd–Steinberg dithering can improve the visual appearance of color transitions.
- Dithering does not necessarily improve numerical image quality metrics.
- The effectiveness of color quantization depends on the characteristics of the original image.

## Project Documentation

The complete academic report includes theoretical background, methodology, Python implementation, experimental results, comparative charts, conclusions and references.

[View Full Project Report (Romanian, PDF)](Project_Report_RO.pdf)

## Project Structure

- `main.py` – Python implementation
- `requirements.txt` – Required Python libraries
- `Project_Report_RO.pdf` – Academic project documentation

## Installation and Usage

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Prepare the input images in the directory specified in the Python script and run:

```bash
python main.py
```

The application automatically processes the images and generates visual comparisons and metric charts.

## Image Sources

The experimental images were obtained from Wikimedia Commons and Public Domain Pictures.

Original authors and source links are listed in the project report. The images remain subject to their respective licenses.

## Authors

- Fabritia Lucut
- Armina Lucut

## Project Status

**Implementation, experimental evaluation and documentation completed.**

## Future Improvements

- Comparison with additional color quantization algorithms.
- Evaluation using a larger and more diverse image dataset.
- Processing time and computational performance analysis.

## Academic Context

- Technical University of Cluj-Napoca
- Faculty of Electronics, Telecommunications and Information Technology
- Master's Degree – Technologies, Systems and Applications for e-Activities
- Course: Multimedia Systems
- Academic Year: 2026–2027
