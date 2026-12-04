# DisasterSense 🌍

**AI-Powered Satellite & Aerial Disaster Intelligence Platform**

[🚀 **Live Demo: Open DisasterSense**](https://disastersense-lipika1406.streamlit.app/)

DisasterSense is an experimental Streamlit application that analyses uploaded images for potential flood-, fire-, and smoke-related visual features using pretrained image-classification models.

> **Research prototype:** Model outputs are experimental classification scores. They are not calibrated probabilities, verified disaster alerts, measurements of affected area, or a substitute for official emergency information.

## Features

- **Flood classification:** Uses the `MITLL/LADI-v2-classifier-small` image-classification model and displays the five highest-scoring labels.
- **Water vs. flooding comparison:** Separately displays the `water_any` and `flooding_any` label scores when those labels are present in the model output.
- **Wildfire image classification:** Uses the `24f2000010/fire-detection-siglip2` model to classify uploaded images and display its highest-scoring labels.
- **Rule-based result summaries:** Produces explanatory summaries from the flood and wildfire model outputs.
- **Image preprocessing:** Corrects EXIF orientation, converts images to RGB, and limits the longest image dimension before inference.
- **Streamlit interface:** Lets users choose Flood, Wildfire, or both analyses for an uploaded image.

## Project Structure

```text
DisasterSense/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
└── modules/
    ├── __init__.py
    ├── detector.py
    ├── wildfire_detector.py
    ├── disaster_analysis.py
    └── image_processing.py
```

## Requirements

- Python 3.10–3.12 (Python 3.12 recommended for the current deployment setup)
- Git (optional, for cloning and contributing)
- Internet access on first run so Transformers can download the model files

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/lipika1406/DisasterSense.git
cd DisasterSense
```

### 2. Create and activate a virtual environment

**Windows Command Prompt:**

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Start the application

```bash
python -m streamlit run app.py
```

Streamlit will print a local URL in the terminal, usually `http://localhost:8501`.

## How to Use

1. Open DisasterSense in your browser.
2. Upload a JPG or PNG image.
3. Select **Flood**, **Wildfire**, or both under **Analyses**.
4. Select **Run analysis**.
5. Review the model scores and the rule-based interpretation cards.

The flood model and wildfire model run independently. The first inference for each model may take longer because the pretrained model weights need to be downloaded and loaded.

## Models

| Task | Model ID | Output used by the app |
|---|---|---|
| Flood-related aerial image classification | `MITLL/LADI-v2-classifier-small` | Multi-label scores, including `water_any` and `flooding_any` when returned |
| Fire / smoke image classification | `24f2000010/fire-detection-siglip2` | Image-classification labels and scores |

Model identifiers are included here for reproducibility. Review each model's Hugging Face model card and licence before research, redistribution, or commercial use.

## Limitations & Responsible Use

- The flood model is trained on low-altitude disaster imagery; it should not be assumed to provide validated satellite flood mapping.
- The wildfire model's performance on satellite, aerial, and ground imagery must be evaluated on representative labelled test data before making operational claims.
- Model scores are not necessarily calibrated probabilities and should not be interpreted as the probability that a disaster is occurring.
- The application does not automatically determine image geolocation, map disaster boundaries, estimate burned or flooded area, or issue official alerts.
- Predictions can be wrong because of image quality, domain differences, weather, lighting, sensor differences, and model limitations.
- Do not use this prototype as the sole basis for emergency response or safety-critical decisions. Consult official local authorities and validated data sources.

## Deployment

**Live application:** [https://disastersense-lipika1406.streamlit.app/](https://disastersense-lipika1406.streamlit.app/)

The app is deployed on [Streamlit Community Cloud](https://share.streamlit.io/) by connecting this GitHub repository and setting the main file path to `app.py`. Dependencies are installed from `requirements.txt`.

Cloud services have resource limits. Loading both PyTorch-based models may require more memory than a free hosting instance provides. Test each analysis after deployment and choose an appropriate hosting tier if necessary.

## Repository

[https://github.com/lipika1406/DisasterSense](https://github.com/lipika1406/DisasterSense)

## Author

Developed by **LIPIKA B M | @lipika1406 |**.  
**B.E. Robotics and Artificial Intelligence, Bangalore Institute of Technology**
