from django.shortcuts import render, redirect

def calculate_bmi(weight, height):
    return round(weight / ((height / 100) ** 2), 2)

def health_form(request):
    if request.method == 'POST':
        height = float(request.POST.get('height'))
        weight = float(request.POST.get('weight'))
        bmi = calculate_bmi(weight, height)
        return render(request, 'bmiapp/result.html', {'bmi': bmi})
    return render(request, 'bmiapp/health_form.html')  # Corrected path

def result(request):
    return render(request, 'bmiapp/result.html')