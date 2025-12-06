from django.shortcuts import render, get_object_or_404
from .models import Person

def home(request):
    persons = Person.objects.all()
    return render(request, "portfolio/home.html", {"persons": persons})

def resume_detail(request, person_id):
    person = get_object_or_404(Person, id=person_id)
    skills_list = person.skills.split(',')
    return render(request, "portfolio/resume.html", {
        "person": person,
        "skills_list": skills_list
    })
