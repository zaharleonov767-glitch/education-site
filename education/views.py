from django.shortcuts import render, get_object_or_404
from .models import Subject, Material

def home(request):
    subjects = Subject.objects.all()
    return render(request, 'education/home.html', {'subjects': subjects})

def subject_detail(request, subject_name):
    subject = get_object_or_404(Subject, name=subject_name)
    materials = Material.objects.filter(subject=subject)
    return render(request, 'education/subject_detail.html', {
        'subject': subject,
        'materials': materials
    })

def telegram_bot(request):
    telegram_link = "https://t.me/your_bot_username"
    return render(request, 'education/telegram_bot.html', {'telegram_link': telegram_link})