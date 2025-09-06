# 🍽️ Tip Prediction Django App

A comprehensive machine learning web application that predicts restaurant tip amounts using Django and XGBoost. This project demonstrates the complete ML deployment pipeline from data preprocessing to web deployment.

## 🌟 Live Demo
> The project is deployed at [Tip Prediction Django App](https://django.codanics.com/)

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Model Training](#model-training)
- [Django Implementation](#django-implementation)
- [API Endpoints](#api-endpoints)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)

## 🔍 Overview
This application uses the famous **Tips dataset** to predict tip amounts based on various factors including:
- Total bill amount
- Party size
- Gender
- Smoking preference
- Day of the week
- Time of day (Lunch/Dinner)

The machine learning model is built using **XGBoost** and deployed through a **Django** web interface with a modern, responsive design.

## ✨ Features
- 🤖 **ML Model**: XGBoost regression model for accurate tip predictions
- 🎨 **Modern UI**: Clean, responsive web interface
- 📱 **Mobile Friendly**: Works seamlessly on all devices
- ⚡ **Fast Predictions**: Real-time prediction results
- 🔄 **Form Validation**: Client and server-side validation
- 📊 **Feature Engineering**: Proper encoding of categorical variables
- 🏠 **Landing Page**: Attractive home page with navigation

## 📁 Project Structure
```
ML_Model_Django/
├── README.md
├── requirements.txt
├── ml_project/
│   ├── 01_ml.ipynb          # ML model training notebook
│   ├── data/
│   │   └── tips.csv         # Training dataset
│   └── models/
│       └── xgb_model.pkl    # Trained XGBoost model
└── tip_prediction/          # Django project
    ├── manage.py
    ├── db.sqlite3
    ├── ml_app/              # Django app
    │   ├── forms.py         # Form definitions
    │   ├── views.py         # View functions
    │   ├── urls.py          # URL patterns
    │   ├── models.py        # Database models
    │   ├── static/          # Static files (CSS, JS)
    │   └── templates/       # HTML templates
    └── tip_prediction/      # Django settings
        ├── settings.py
        ├── urls.py
        └── wsgi.py
```

## 📋 Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Git (for version control)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd ML_Model_Django
```

### 2. Create Virtual Environment
We recommend using a virtual environment to manage dependencies:

```bash
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# For Windows (PowerShell)
.venv\Scripts\Activate.ps1

# For Windows (Command Prompt)
.venv\Scripts\activate

# For Windows (Git Bash)
source .venv/Scripts/activate

# For Linux/Mac
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
# Install all required packages
pip install -r requirements.txt

# Or install manually:
pip install django numpy pandas matplotlib seaborn plotly scikit-learn xgboost ipykernel
```

### 4. Verify Installation
```bash
# Check if all packages are installed correctly
pip list
```

## 🎯 Usage

### Running the Application
1. Navigate to the Django project directory:
```bash
cd tip_prediction
```

2. Run database migrations (if any):
```bash
python manage.py migrate
```

3. Start the development server:
```bash
python manage.py runserver
```

4. Open your browser and visit:
   - **Landing Page**: http://127.0.0.1:8000/
   - **Prediction Page**: http://127.0.0.1:8000/predict/

### Using the Tip Predictor
1. Visit the landing page
2. Click on "Predict Tips" to go to the prediction form
3. Fill in the required information:
   - **Total Bill**: Amount in dollars
   - **Party Size**: Number of people
   - **Gender**: Male or Female
   - **Smoker**: Yes or No
   - **Day**: Day of the week
   - **Time**: Lunch or Dinner
4. Click "Predict Tip" to get the prediction result

## 🤖 Model Training

The machine learning model is trained using the Tips dataset from Seaborn. Here's the complete process:

### Data Preprocessing
- **Dataset**: Tips dataset (244 records)
- **Features**: total_bill, size, sex, smoker, day, time
- **Target**: tip amount
- **Encoding**: Label encoding for categorical variables

### Model Training Process
1. **Data Loading**: Load tips dataset from seaborn
2. **Feature Engineering**: 
   - Encode categorical variables (sex, smoker, day, time)
   - Split features and target variable
3. **Train-Test Split**: 80-20 split with random state 42
4. **Model Training**: XGBoost Regressor
5. **Model Evaluation**: Performance metrics calculation
6. **Model Saving**: Pickle format for deployment

### View Training Process
Check the complete ML training process in: `ml_project/01_ml.ipynb`

## 🌐 Django Implementation

### Application Architecture
The Django application follows the MVC pattern:

#### Models (`ml_app/models.py`)
- Currently uses the pre-trained model
- No database models required for predictions

#### Views (`ml_app/views.py`)
- **`landing`**: Renders the home page
- **`predict`**: Handles form submission and predictions
- **`home`**: Alternative home view

#### Forms (`ml_app/forms.py`)
```python
class TipPredictionForm(forms.Form):
    total_bill = forms.FloatField(label='Total Bill ($)')
    size = forms.IntegerField(label='Party Size')
    sex = forms.ChoiceField(choices=[('Female', 'Female'), ('Male', 'Male')])
    smoker = forms.ChoiceField(choices=[('No', 'No'), ('Yes', 'Yes')])
    day = forms.ChoiceField(choices=DAY_CHOICES)
    time = forms.ChoiceField(choices=TIME_CHOICES)
```

#### Templates
- **`base.html`**: Base template with navigation
- **`landing.html`**: Attractive landing page
- **`predict.html`**: Prediction form
- **`result.html`**: Prediction results display

## 🛣️ API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Landing page |
| `/predict/` | GET/POST | Tip prediction form and processing |
| `/home/` | GET | Alternative home page |

## 🛠️ Technologies Used

### Backend
- **Django 5.2.6**: Web framework
- **Python 3.8+**: Programming language
- **XGBoost**: Machine learning algorithm
- **Pandas & NumPy**: Data manipulation
- **Scikit-learn**: ML preprocessing
- **Pickle**: Model serialization

### Frontend  
- **HTML5**: Markup language
- **CSS3**: Styling and responsive design
- **Bootstrap**: CSS framework
- **JavaScript**: Client-side interactions

### Development Tools
- **Jupyter Notebook**: Model development
- **VS Code**: Code editor
- **Git**: Version control

## 📊 Model Performance

The XGBoost model shows excellent performance on the tips dataset:
- **Algorithm**: XGBoost Regressor
- **Training Data**: 195 samples (80%)
- **Test Data**: 49 samples (20%)
- **Features**: 6 input features after encoding
- **Prediction Range**: Continuous tip values

## 🔧 Configuration

### Django Settings
Key settings in `tip_prediction/settings.py`:
- Debug mode enabled for development
- SQLite database (default)
- Static files configuration
- Template directories

### Model Path
The model is loaded from: `ml_project/models/xgb_model.pkl`

## 🚀 Deployment

### Local Development
Follow the installation steps above.

### Production Deployment
1. Set `DEBUG = False` in settings.py
2. Configure allowed hosts
3. Set up static file serving
4. Use a production database (PostgreSQL/MySQL)
5. Use a production server (Gunicorn + Nginx)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -am 'Add some feature'`
4. Push to the branch: `git push origin feature-name`
5. Submit a pull request

## 📝 Development Notes

### Adding New Features
- **New ML Models**: Add to `ml_project/models/`
- **New Forms**: Update `ml_app/forms.py`
- **New Views**: Add to `ml_app/views.py`
- **New Templates**: Add to `ml_app/templates/ml_app/`

### Troubleshooting
- **Model Not Found**: Check the model path in `views.py`
- **Import Errors**: Verify all packages are installed
- **Template Errors**: Check template paths in settings
- **Static Files**: Run `python manage.py collectstatic`

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Contact


# About the Author

<div style="background-color: #f8f9fa; border-left: 5px solid #28a745; padding: 20px; margin-bottom: 20px; border-radius: 5px;">
  <h2 style="color: #28a745; margin-top: 0; font-family: 'Poppins', sans-serif;">Muhammad Atif Latif</h2>
  <p style="font-size: 16px; color: #495057;">Data Scientist & Machine Learning Engineer</p>
  
  <p style="font-size: 15px; color: #6c757d; margin-top: 15px;">
    Passionate about building AI solutions that solve real-world problems. Specialized in machine learning, 
    deep learning, and data analytics with experience implementing production-ready models.
  </p>
</div>

## Connect With Me

<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 15px;">
  <a href="https://github.com/m-Atif-Latif" target="_blank">
    <img src="https://img.shields.io/badge/GitHub-Follow-212121?style=for-the-badge&logo=github" alt="GitHub">
  </a>
  <a href="https://www.kaggle.com/matiflatif" target="_blank">
    <img src="https://img.shields.io/badge/Kaggle-Profile-20BEFF?style=for-the-badge&logo=kaggle" alt="Kaggle">
  </a>
  <a href="https://www.linkedin.com/in/muhammad-atif-latif-13a171318" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge&logo=linkedin" alt="LinkedIn">
  </a>
  <a href="https://x.com/mianatif5867" target="_blank">
    <img src="https://img.shields.io/badge/Twitter-Follow-1DA1F2?style=for-the-badge&logo=twitter" alt="Twitter">
  </a>
  <a href="https://www.instagram.com/its_atif_ai/" target="_blank">
    <img src="https://img.shields.io/badge/Instagram-Follow-E4405F?style=for-the-badge&logo=instagram" alt="Instagram">
  </a>
  <a href="mailto:muhammadatiflatif67@gmail.com">
    <img src="https://img.shields.io/badge/Email-Contact-D14836?style=for-the-badge&logo=gmail" alt="Email">
  </a>
</div>

---

<div style="font-size: 14px; color: #6c757d; text-align: center; margin-top: 20px;">
  Thank you for reviewing this notebook on Linear Regression and Advanced Model Comparison.
  <br>
  Feel free to reach out if you have any questions or suggestions!
</div>

---

⭐ **Star this repository if you found it helpful!**
