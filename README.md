# MEDIBOT – Medical Chatbot with ML Explanations

A machine learning-based medical chatbot that analyses user-reported symptoms and provides condition predictions with confidence scores through an interactive web application.
## Project Overview

**Project Name:** CHECK MEDI  
**Project Type:** AI/ML-Based Medical Chatbot  
**Technologies:** Python, Flask, NumPy, HTML, CSS, JavaScript

CHECK MEDI is a web-based medical chatbot developed to provide symptom-based information using a custom neural network model. It combines machine learning, a Flask backend and an interactive frontend to process user inputs and display prediction results.

## Key Features

- **Symptom Analysis:** Processes user-entered symptoms to generate condition predictions.
- **Machine Learning:** Uses a custom neural network with Bag-of-Words feature extraction.
- **Confidence Scoring:** Displays a confidence score alongside predictions.
- **Interactive Chat Interface:** Provides a user-friendly interface for symptom-based interaction.
- **Safety-Focused Responses:** Designed for educational and informational purposes.

## Technical Architecture

1. **Frontend:** HTML, CSS and JavaScript for the chatbot interface.
2. **Backend:** Python Flask for application handling and chatbot communication.
3. **Machine Learning:** NumPy-based neural network and Bag-of-Words processing.
4. **Model Storage:** Serialized trained model using Joblib.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Machine Learning | NumPy, Neural Networks |
| Feature Extraction | Bag-of-Words |
| Model Storage | Joblib |
| Frontend | HTML, CSS, JavaScript |

## Project Structure

```text
medibotX/
│
├── app.py
├── medical_bot.py
├── medical_model.joblib
├── index.html
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/divi-2005/medibotX.git
cd medibotX
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
python app.py
```

6. Open the application in your browser using the local Flask address displayed in the terminal.

## Project Documentation

Detailed project documentation covers the system architecture, implementation approach, model specifications, API documentation, deployment and safety considerations.

## Limitations

- Currently supports English symptom inputs.
- Predictions are based on the trained machine learning model.
- Intended only for educational and informational purposes.
- Not a substitute for professional medical diagnosis or treatment.
- Not intended for medical emergencies.

## Future Enhancements

- Support for additional languages.
- Improved model performance and evaluation.
- Enhanced explainability and visualization.
- Voice-based interaction.
- Expanded symptom and condition coverage.

## Author

**Divyalakshmi D**

Electronics and Communication Engineering

## Disclaimer

CHECK MEDI is an educational project. Its predictions should not be used as a basis for self-diagnosis, treatment decisions or emergency medical care. Always consult qualified healthcare professionals.
