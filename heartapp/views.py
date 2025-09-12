from django.shortcuts import render
from django.http import FileResponse
from django.conf import settings
from django.shortcuts import render
import joblib
import numpy as np
import os
import pandas as pd
from django.conf import settings

# Load model
model_path = os.path.join(settings.BASE_DIR,"heartapp", "Model", "heart_rotf_model.joblib")
model = joblib.load(model_path)

# Column names must match training data
feature_names = [
    "age", "sex", "cp", "trestbps", "chol", "fbs",
    "restecg", "thalach", "exang", "oldpeak",
    "slope", "ca", "thal"
]
# Create your views here.
def homes(request):
    return render(request, 'heart/homes.html')
def aboutus(request):
    return render(request, 'heart/aboutus.html')
def research(request):
    return render(request, 'heart/researchwork.html')

def login(request):
    return render(request, 'heart/login.html')

def signup(request):
    return render(request, 'heart/signup.html')

def input(request):
    return render(request, 'heart/input.html')

def feedback(request):
    return render(request, 'heart/feedback.html')

def result(request):
    if request.method == "POST":
        # Collect form inputs
        age = float(request.POST.get("age"))
        sex = float(request.POST.get("sex"))
        cp = float(request.POST.get("cp"))
        trestbps = float(request.POST.get("trestbps"))
        chol = float(request.POST.get("chol"))
        fbs = float(request.POST.get("fbs"))
        restecg = float(request.POST.get("restecg"))
        thalach = float(request.POST.get("thalach"))
        exang = float(request.POST.get("exang"))
        oldpeak = float(request.POST.get("oldpeak"))
        slope = float(request.POST.get("slope"))
        ca = float(request.POST.get("ca"))
        thal = float(request.POST.get("thal"))

        # Prepare input as DataFrame
        input_data = pd.DataFrame(
            [[age, sex, cp, trestbps, chol, fbs,
              restecg, thalach, exang, oldpeak,
              slope, ca, thal]],
            columns=feature_names
        )

        # Predict
        prediction = model.predict(input_data)[0]

        # Pass result to template
        return render(request, "heart/result.html", {"prediction": int(prediction)})
    
    return render(request, "heart/home.html")

def download_research_paper(request):
    file_path = os.path.join(settings.BASE_DIR, 'static', 'pdf', 'ResearchPaper.pdf')
    return FileResponse(open(file_path, 'rb'), as_attachment=True)

#     #

