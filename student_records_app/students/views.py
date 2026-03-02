from django.http import HttpResponse
from django.template import loader
from .models import StudentInformation
from .forms import StudentInformationForm
from django.shortcuts import render, redirect


# Create your views here.
def students(request):
    template = loader.get_template('student_list.html')
    return HttpResponse(template.render())

def student_list(request):
    students = StudentInformation.objects.all()
    return render(request, "student_list.html", {"students": students})


def create_student(request):
    if request.method == "POST":
        form = StudentInformationForm(request.POST) 
        if form.is_valid():
            form.save() 
            return redirect("student_form") 
    else:
        form = StudentInformationForm() 

    context = {'form': form}
    return render(request, 'student_form.html', context)