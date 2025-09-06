from django.shortcuts import render
from django.contrib import messages
from .forms import TipPredictionForm
import pickle
import numpy as np
import os
from django.conf import settings

# Load the ML model once when the module is imported
MODEL_PATH = os.path.join(settings.BASE_DIR.parent, 'ml_project', 'models', 'xgb_model.pkl')

try:
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
except FileNotFoundError:
    model = None
    print(f"Model file not found at: {MODEL_PATH}")

def landing(request):
    """Landing page view"""
    return render(request, 'ml_app/landing.html')

def predict(request):
    prediction = None
    form_data = None
    
    if request.method == 'POST':
        form = TipPredictionForm(request.POST)
        if form.is_valid():
            # Get form data
            total_bill = form.cleaned_data['total_bill']
            sex = form.cleaned_data['sex']
            smoker = form.cleaned_data['smoker']
            day = form.cleaned_data['day']
            time = form.cleaned_data['time']
            size = form.cleaned_data['size']
            
            # Store form data to display on result
            form_data = {
                'total_bill': total_bill,
                'sex': sex,
                'smoker': smoker,
                'day': day,
                'time': time,
                'size': size
            }
            
            # Encode categorical variables (same as in notebook)
            # Sex: Female=0, Male=1
            sex_encoded = 0 if sex == 'Female' else 1
            
            # Smoker: No=0, Yes=1
            smoker_encoded = 0 if smoker == 'No' else 1
            
            # Day: Fri=0, Mon=1, Sat=2, Sun=3, Thu=4, Tue=5, Wed=6
            day_mapping = {'Fri': 0, 'Mon': 1, 'Sat': 2, 'Sun': 3, 'Thu': 4, 'Tue': 5, 'Wed': 6}
            day_encoded = day_mapping[day]
            
            # Time: Dinner=0, Lunch=1
            time_encoded = 0 if time == 'Dinner' else 1
            
            # Make prediction
            if model is not None:
                try:
                    # Create feature array: [total_bill, size, sex, smoker, day, time]
                    features = np.array([[total_bill, size, sex_encoded, smoker_encoded, day_encoded, time_encoded]])
                    prediction = model.predict(features)[0]
                    prediction = round(prediction, 2)
                    
                    # Calculate tip percentage
                    tip_percentage = round((prediction / total_bill) * 100, 1)
                    prediction_data = {
                        'tip_amount': prediction,
                        'tip_percentage': tip_percentage
                    }
                    
                except Exception as e:
                    messages.error(request, f"Error making prediction: {str(e)}")
                    prediction_data = None
            else:
                messages.error(request, "ML model is not available. Please check if the model file exists.")
                prediction_data = None
                
            return render(request, 'ml_app/result.html', {
                'form_data': form_data,
                'prediction': prediction_data
            })
    else:
        form = TipPredictionForm()
    
    return render(request, 'ml_app/predict.html', {'form': form})
