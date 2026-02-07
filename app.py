import streamlit as st
import requests
import base64
from PIL import Image
import io
import json

# Set page configuration
st.set_page_config(
    page_title="Handwriting to Text Converter",
    page_icon="📝",
    layout="wide"
)

# Custom CSS for better aesthetics
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #ff4b4b;
        color: white;
        height: 3em;
        border-radius: 10px;
    }
    .uploaded-img {
        border-radius: 10px;
        box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("📝 Handwritten Text to Text Converter")
st.markdown("Upload an image of handwritten text, and we'll convert it to digital text using **qwen2-vl:2b** via Ollama.")

# Sidebar for checks
with st.sidebar:
    st.header("Status Check")
    if st.button("Check Ollama Connection"):
        try:
            response = requests.get("http://localhost:11434/")
            if response.status_code == 200:
                st.success("Ollama is running! ✅")
            else:
                st.warning("Ollama might be running but returned an unexpected status.")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to Ollama. Make sure it's running on port 11434 ❌")

    st.info("""
    **Prerequisites:**
    1. Install [Ollama](https://ollama.com/)
    2. Run `ollama pull qwen2-vl:2b`
    3. Run `ollama serve` (or just open the app)
    """)

# Main content
col1, col2 = st.columns([1, 1])

uploaded_file = st.file_uploader("Choose an image...", type=['png', 'jpg', 'jpeg'])

if uploaded_file is not None:
    # Display the image
    image = Image.open(uploaded_file)
    with col1:
        st.subheader("Original Image")
        st.image(image, caption='Uploaded Handwriting', use_column_width=True)

    # Convert to base64
    buffered = io.BytesIO()
    image.save(buffered, format=image.format)
    img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")

    with col2:
        st.subheader("Converted Text")
        if st.button("Convert to Text 🚀"):
            with st.spinner('Analyzing handwriting...'):
                try:
                    payload = {
                        "model": "qwen2-vl:2b",
                        "prompt": "Identify the handwritten text in this image and output ONLY the text content. Do not add any introductory or concluding remarks.",
                        "stream": False,
                        "images": [img_str]
                    }
                    response = requests.post("http://localhost:11434/api/generate", json=payload)
                    
                    if response.status_code == 200:
                        result = response.json()
                        extracted_text = result.get('response', '')
                        st.text_area("Result", value=extracted_text, height=400)
                        st.balloons()
                    else:
                        st.error(f"Error: {response.status_code} - {response.text}")
                except requests.exceptions.ConnectionError:
                    st.error("Failed to connect to Ollama. Is it running?")
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")

