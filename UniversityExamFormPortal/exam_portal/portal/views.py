from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import ExamForm

# Login View
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


# Dashboard
def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')

    return render(request, 'dashboard.html')


# Logout
def user_logout(request):
    logout(request)
    return redirect('login')


# Exam Form
def exam_form(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        course = request.POST.get('course')
        year = request.POST.get('year')
        address = request.POST.get('address')
        phone = request.POST.get('phone')

        ExamForm.objects.create(
            user=request.user,
            full_name=full_name,
            course=course,
            year=year,
            address=address,
            phone=phone
        )

        return render(request, 'success.html')

    return render(request, 'form.html')