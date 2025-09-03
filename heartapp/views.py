from django.shortcuts import render
import joblib
from django.http import FileResponse
import os
from django.conf import settings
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
    cls = joblib.load('heartapp/Model/rotation_forest_model.joblib')
    lis = []
    lis.append(request.GET.get('age', 0))  # Default to 0 if 'age' is missing
    lis.append(request.GET.get('sex', 0))
    lis.append(request.GET.get('cp', 0))
    lis.append(request.GET.get('trestbps', 0))
    lis.append(request.GET.get('chol', 0))
    lis.append(request.GET.get('thalach', 0))
    lis.append(request.GET.get('oldpeak', 0))
    lis.append(request.GET.get('ca', 0))
    lis.append(request.GET.get('thal', 0))
    lis.append(request.GET.get('fbs', 0))
    lis.append(request.GET.get('restecg', 0))
    lis.append(request.GET.get('exang', 0))
    lis.append(request.GET.get('slope', 0))

    print(lis)

    ans = cls.predict([lis])
    print(ans)
    return render(request, 'heart/result.html', {'ans': ans})

def download_research_paper(request):
    file_path = os.path.join(settings.BASE_DIR, 'static', 'pdf', 'ResearchPaper.pdf')
    return FileResponse(open(file_path, 'rb'), as_attachment=True)

    #
