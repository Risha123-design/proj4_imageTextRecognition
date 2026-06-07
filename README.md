# AI Image Text Recognition System

## Project Overview

This project uses Optical Character Recognition (OCR)
to extract text from images.

The system reads an image file,
preprocesses the image using OpenCV,
and extracts text using Tesseract OCR.

---

## Features

- Read image files
- Convert image to grayscale
- Noise reduction
- Thresholding
- OCR text extraction
- Display recognized text

---

## Technologies Used

- Python
- OpenCV
- Tesseract OCR
- Pytesseract

---

## Project Structure

```text
proj4_ocr/
│
├── main.py
├── image_processor.py
├── sample_image.jpg
├── requirements.txt
├── README.md
├── .gitignore
└── tesseract_setup.txt
```

---

## Installation

Install required libraries:

```bash
pip install -r requirements.txt
```

Install Tesseract OCR separately.

---

## Run

```bash
python main.py
```

---

## Example Input

```text
sample_image.jpg
```

---

## Example Output

```text
Detected Text

Hello DecodeLabs
Artificial Intelligence
```

---

## Applications

- Document Digitization
- Receipt Processing
- Invoice Reading
- Number Plate Recognition
- Form Processing

---

## Author

DecodeLabs Artificial Intelligence Internship