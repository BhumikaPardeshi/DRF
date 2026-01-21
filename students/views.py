from django.shortcuts import render
from django.http import HttpResponse


def students(request):
    students = [
        { 'id': 1, 'name': 'Bhumika', 'age':20}
    ]
    return HttpResponse(students)