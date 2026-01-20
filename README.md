---
title: Background Remover
emoji: 🖼️
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: "1.28.0"
app_file: app.py
pinned: false
python_version: "3.11.7"
---

# BackgroundEraser

This project is a Streamlit app designed to remove backgrounds from images using AI.

## Prerequisites

- Python 3.11.7 or higher
- pip (Python package installer)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/BackgroundEraser.git
   cd BackgroundEraser
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
2. The app will open in your default web browser, where you can upload images and process them.
3. Click the download button to save the processed image.

## Features

- Automatic background removal using AI
- Support for PNG, JPG, and JPEG formats
- Real-time processing
- Download processed images

## License

This project is licensed under the MIT License - see the LICENSE file for details.
