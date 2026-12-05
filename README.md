



AI-Based Plant Disease Detection System
Project Overview
The AI-Based Plant Disease Detection System is a web application
developed to identify possible plant diseases from uploaded leaf images.
It uses a trained MobileNetV2 deep learning model and a
Streamlit interface.

The current version supports three crops: - Tomato - Potato - Pepper

The model predicts one of 15 supported disease and healthy-leaf
categories.

Current Project Progress
The following development work has been completed:

1. Dataset and Model
Used the PlantVillage dataset.
Prepared a classification task with 15 categories for Tomato,
Potato, and Pepper.
Trained a MobileNetV2 transfer-learning model in Google Colab.
Used an input image size of 224 × 224.
Reported test accuracy during model evaluation: approximately
90.3%.
Saved the trained model as plant_disease_model.keras.
Saved the class labels in class_names.json.
2. Streamlit Web Application
The application currently includes: - Image upload for JPG, JPEG, and
PNG files. - Uploaded image preview and basic image details. - Plant
disease prediction using the trained model. - Prediction confidence
score. - Top 3 predicted categories. - Disease descriptions. -
Prevention and control tips for the supported categories. - A disclaimer
explaining that predictions are preliminary and are not a replacement
for professional agricultural diagnosis.

3. Website Pages
The Streamlit multipage application currently contains:

Page File Purpose

Home Dashboard app.py Project introduction
and dashboard

Disease Detection pages/1_Disease_Detection.py Upload an image and get
a prediction

About Project pages/2_About_Project.py Project information and
objectives

Supported Crops pages/3_Supported_Crops.py Information about
supported crops and
categories

How It Works pages/4_How_It_Works.py Overview of the
detection workflow

Prediction History pages/5_Prediction_History.py Displays previously
saved predictions
4. Prediction History
Prediction records are saved in prediction_history.json.
Each record stores the uploaded filename, predicted disease name,
confidence score, and date/time.
The Prediction History page reads the JSON file and displays the
saved records in a table.
5. Interface Improvements
Added a dashboard layout with information cards.
Added PlantCare AI branding in the sidebar.
Styled the sidebar navigation.
Added a footer to the dashboard.
Used a consistent green theme across the dashboard.
Technologies Used
Python --- application programming language
TensorFlow / Keras --- deep learning model loading and
prediction
MobileNetV2 --- transfer-learning image classification model
Streamlit --- web application interface
NumPy --- image array preparation and prediction processing
Pillow (PIL) --- image loading and resizing
Pandas --- displaying prediction history as a table
JSON --- storing class names and prediction history
Google Colab --- model training environment
Visual Studio Code --- local development environment
Git and GitHub --- source control and project sharing
Project Files
Important project files currently include:

Plant_Disease_Detection/
│
├── app.py
├── plant_disease_model.keras
├── class_names.json
├── prediction_history.json
├── app_backup.py
│
└── pages/
    ├── 1_Disease_Detection.py
    ├── 2_About_Project.py
    ├── 3_Supported_Crops.py
    ├── 4_How_It_Works.py
    └── 5_Prediction_History.py
The venv/ virtual environment folder may also exist locally. It should
generally not be uploaded to GitHub; recreate it on another computer by
installing the required packages.

Running the Project Locally
1. Open the project folder
Open the project folder in Visual Studio Code.

2. Activate the virtual environment
On Windows PowerShell:

.\venv\Scripts\Activate.ps1
If PowerShell blocks script activation in the current terminal session,
run:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Then activate the environment again.

3. Install dependencies
If the packages are not already installed:

python -m pip install --upgrade pip
pip install tensorflow streamlit numpy pillow pandas
4. Start the Streamlit application
Run this command from the project root folder:

streamlit run app.py
Streamlit will display a local address in the terminal. Open that
address in a web browser.

Current Limitations and Known Issues
The current classifier always selects a category from its 15 trained
classes. It does not yet have a reliable image-rejection mechanism for
unrelated inputs such as human or animal photographs.

Crop verification is also not implemented as a separate validation step.
Therefore, an image of one supported crop may be assigned a category
belonging to another supported crop.

A high confidence score alone does not prove that an image is a valid
plant leaf or that the prediction is correct.

These limitations are known and have not yet been fixed. The
application should be treated as a preliminary educational project, not
as a reliable agricultural diagnostic service.

Planned Improvements
The next development phase is intended to address the known
classification limitations:

Add a mechanism to reject non-plant images.
Add crop verification for Tomato, Potato, and Pepper.
Validate predictions before displaying disease information.
Test the system with supported leaves, unsupported plant images, and
unrelated images.
Improve prediction reliability and user-facing error messages.
These improvements are planned; they are not part of the currently
completed implementation.

Disclaimer
This application provides preliminary AI-based predictions for the
supported categories. Results may be incorrect, especially for images
outside the training categories. Do not make crop-treatment decisions
solely on the basis of this application. Consult a qualified
agricultural expert for diagnosis and treatment advice.

Project Status
Current status: Core model integration, Streamlit dashboard,
information pages, and prediction history have been implemented. Image
rejection and crop verification remain pending.



#

