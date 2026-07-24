import streamlit as st
from PIL import Image

from predict import predict_resnet

st.set_page_config(
    page_title="SnapID — Image Classifier",
    page_icon="🖼️",
    layout="centered"
)

st.title("🖼️ SnapID — Image Classifier")
st.caption("Upload a photo and let AI identify what's in it.")

uploaded = st.file_uploader(
    "Upload an image (JPG, JPEG, PNG)",
    type=["jpg", "jpeg", "png"]
)

if uploaded is not None:

    image = Image.open(uploaded)

    st.image(image, caption="Uploaded Image")

    with st.spinner("Analyzing image..."):
        predictions = predict_resnet(image, top_k=5)

    st.subheader("Top Predictions")

    for label, prob in predictions:
        st.write(f"**{label}**")
        st.progress(prob, text=f"{prob*100:.1f}%")

else:
    st.info("👆 Please upload an image to start.")