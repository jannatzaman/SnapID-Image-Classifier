# SnapID - AI Image Classifier Web App

SnapID is an AI-based image classification web application built using Python, PyTorch, and Streamlit. This application allows users to upload images and get predictions using a pre-trained ResNet18 Convolutional Neural Network (CNN) model.

## Features

- Upload images through a web interface
- AI-based image classification
- Pretrained ResNet18 deep learning model
- Top-5 predictions with confidence scores
- Fast inference using PyTorch
- Simple Streamlit deployment

## Technologies Used

- Python
- PyTorch
- Torchvision
- Streamlit
- Pillow
- NumPy

## Project Structure

project2-image-classifier/

├── app.py              - Streamlit user interface  
├── predict.py          - Image preprocessing and prediction logic  
├── requirements.txt    - Required Python packages  
└── README.md           - Project documentation  


## Installation and Setup

First, clone the repository:

git clone your-github-repository-link

Create a virtual environment:

python -m venv venv

Activate virtual environment:

Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt


## Run Application

Start the Streamlit application:

streamlit run app.py

The application will open in your browser where you can upload an image and get prediction results.


## Model Information

This project uses ResNet18, a Convolutional Neural Network (CNN) model pre-trained on the ImageNet dataset.

The pre-trained model already learned important image features such as:

- Edges
- Shapes
- Textures
- Object patterns

The model performs image classification without additional training.


## Working Flow

User uploads image

        ↓

Streamlit Application

        ↓

Image Preprocessing

        ↓

Pre-trained ResNet18 Model

        ↓

Prediction Result


## Future Improvements

- Train a custom CNN model
- Add more datasets
- Improve model accuracy
- Add explainable AI features


## Author
Jannat Zaman