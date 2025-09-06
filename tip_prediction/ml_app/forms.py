from django import forms

class TipPredictionForm(forms.Form):
    SEX_CHOICES = [
        ('Female', 'Female'),
        ('Male', 'Male'),
    ]
    
    SMOKER_CHOICES = [
        ('No', 'No'),
        ('Yes', 'Yes'),
    ]
    
    DAY_CHOICES = [
        ('Sun', 'Sunday'),
        ('Mon', 'Monday'), 
        ('Tue', 'Tuesday'),
        ('Wed', 'Wednesday'),
        ('Thu', 'Thursday'),
        ('Fri', 'Friday'),
        ('Sat', 'Saturday'),
    ]
    
    TIME_CHOICES = [
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
    ]
    
    total_bill = forms.FloatField(
        label='Total Bill ($)',
        min_value=0.01,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter total bill amount',
            'step': '0.01'
        })
    )
    
    sex = forms.ChoiceField(
        choices=SEX_CHOICES,
        label='Gender',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    smoker = forms.ChoiceField(
        choices=SMOKER_CHOICES,
        label='Smoker',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    day = forms.ChoiceField(
        choices=DAY_CHOICES,
        label='Day of Week',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    time = forms.ChoiceField(
        choices=TIME_CHOICES,
        label='Meal Time',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    size = forms.IntegerField(
        label='Party Size',
        min_value=1,
        max_value=20,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Number of people'
        })
    )