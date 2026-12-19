import json
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from firebase_admin import firestore, auth as firebase_auth
from .forms import ContactForm
from .firebase_config import db

def home(request):
    return render(request, 'myApp/home.html', {'user_name': 'Ganesh'})

def login_view(request):
    if request.method == 'POST':
        username_input = request.POST.get('username')
        password_input = request.POST.get('password')
        user = authenticate(request, username=username_input, password=password_input)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'myApp/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            db.collection('submissions').add({
                'name': data['name'],
                'email': data['email'],
                'message': data['message'],
                'created_at': firestore.SERVER_TIMESTAMP
            })
            messages.success(request, 'Saved to Firebase successfully!')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'myApp/contact.html', {'form': form})

def firebase_verify_view(request):
    if request.method == 'POST':
        try:
            body = json.loads(request.body)
            id_token = body.get('idToken')
            
            # Verify token with Firebase Admin SDK
            decoded_token = firebase_auth.verify_id_token(id_token)
            email = decoded_token.get('email')
            is_verified = decoded_token.get('email_verified', False)

            if not is_verified:
                return JsonResponse({
                    'status': 'error',
                    'message': 'Please verify your email address before logging in.'
                }, status=403)

            # Log user into Django session
            user, _ = User.objects.get_or_create(username=email, defaults={'email': email})
            login(request, user)
            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
            
    return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=405)
