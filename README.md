# Handwriting to Text Converter

This simple Streamlit application uses the `qwen2-vl:2b` Vision-Language Model via Ollama to convert handwritten text from images into digital text.

## Prerequisites

1.  **Install Ollama**: Download and install from [ollama.com](https://ollama.com/).
2.  **Pull the Model**: Open your terminal (Command Prompt or PowerShell) and run:
    ```bash
    ollama pull qwen2-vl:2b
    ```
3.  **Start Ollama**: Ensure Ollama is running. It usually starts automatically after installation, or you can run `ollama serve`.

## Installation

1.  Install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```

## Running the App

1.  Run the Streamlit application:
    ```bash
    streamlit run app.py
    ```
2.  The app will open in your default web browser (usually at `http://localhost:8501`).

## Usage

1.  Upload an image containing handwritten text (PNG, JPG, JPEG).
2.  Click the **Convert to Text 🚀** button.
3.  Wait for the model to process the image and display the text.
