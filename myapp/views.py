from django.shortcuts import render
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
import numpy as np
import os
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.conf import settings

model = load_model('newx_model.h5')

class_names = ['Benign', 'Malignant', 'Normal thyroid']

def index(request):
    if request.method == 'POST' and request.FILES['image']:
        image = request.FILES['image']
        fs = FileSystemStorage(location='uploads/')  
        filename = fs.save(image.name, image)
        file_url = fs.url(filename)

        # Construct the full path to the saved image
        image_full_path = os.path.join(fs.location, filename)

        # Load and preprocess the image
        img = load_img(image_full_path, target_size=(256, 256))
        img_array = img_to_array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        # Predict the class
        prediction = model.predict(img_array)
        predicted_class = class_names[np.argmax(prediction)]

        return render(request, 'result.html', {'file_url': file_url, 'predicted_class': predicted_class})
    return render(request, 'index.html')
def result(request):
    return render(request, 'result.html')

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        if username and password:
            user= User.objects.create_user(username=username, password=password)
            user.save()
            return redirect("myapp:login")
    return render(request, "register.html")
def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        print(f"Attempting to authenticate user: {username} with password: {password}")
        
        user= authenticate(username=username, password=password)
        if user is not None:
            auth_login(request, user)
            print(f"Authentication success for user: {username}")
            return redirect("myapp:index")
        else:
            print(f"Authentication failed for user {username}. Enter correct details....!")
            return render(request,"login.html", {"Error": "Invalid username or password"})
    return render(request, "login.html")

def performance(request):
    return render(request, "performance.html")

def chart(request):
    return render(request,"chart.html")

def home(request):
    return render(request, "home.html")
