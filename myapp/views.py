from django.http import JsonResponse
from .models import Student
import json


def home(request):
    return JsonResponse({"message": "Welcome to MyApp API"})
    return JsonResponse(data, json_dumps_params={'indent': 4})

# List all students
def student_list(request):
    students = Student.objects.all().values()
    return JsonResponse(list(students), safe=False)

# Add a student
def student_create(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        student = Student.objects.create(
            name=data['name'],
            email=data['email'],
            age=data['age'],
            course=data['course']
        )
        return JsonResponse({'id': student.id, 'message': 'Student created'})

# Update a student
def student_update(request, id):
    if request.method == 'PUT':
        data = json.loads(request.body)
        student = Student.objects.get(id=id)
        student.name = data.get('name', student.name)
        student.email = data.get('email', student.email)
        student.age = data.get('age', student.age)
        student.course = data.get('course', student.course)
        student.save()
        return JsonResponse({'message': 'Student updated'})

# Delete a student
def student_delete(request, id):
    if request.method == 'DELETE':
        student = Student.objects.get(id=id)
        student.delete()
        return JsonResponse({'message': 'Student deleted'})

