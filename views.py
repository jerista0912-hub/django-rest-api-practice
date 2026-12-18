from django.shortcuts import render,HttpResponse,redirect
from rest_framework import viewsets
from .serializers import studentSerializer
from . models import student

class studentViewset(viewsets.ModelViewSet):
    queryset=student.objects.all()
    serializer_class=studentSerializer
    

def home(register):
    return HttpResponse("Welcome to  the Student Management System")
def register(request):
    if  request.method=="POST":
        name=request.POST.get('name')
        age=request.POST.get('age')
        department=request.POST.get('dept')
        email=request.POST.get('email')
        print("Received:",name,age,department,email)
        student.objects.create(
            name=name,
            age=age,
            department=department,
            email=email

        )
        return redirect("register")
    return render(request,'students/register.html')

def student_list(request):
    students=student.objects.all()
    return render(request,'students/student_list.html',{'students':students})


def search_student(request):
    query=request.POST.get('q')
    students=student.objects.filter(name__icontains=query)if query else student.objects.none()
    return render(request,'students/search_student.html',{'students':students})

def edit_student(request,id):
    student_obj=student.objects.get(id=id)
    if request.method=="POST":
        student_obj.name=request.POST.get('name')
        student_obj.age=request.POST.get('age')
        student_obj.department=request.POST.get('dept')
        student_obj.email=request.POST.get('email')
        student_obj.save()
        return redirect('student_list')
    return render(request,'students/edit_student.html',{'student':student_obj})

def delete_student(request, id):
    student_delete=student.objects.get(id=id)
    if request.method=="POST":
        student_delete.delete()
        return redirect('student_list')
    return render(request, "students/delete_student.html",{'student_d':student_delete})



    