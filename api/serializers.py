from rest_framework import serializers
from students.models import Student
from employees.models import Employee

class StudentSerializer(serializers.ModelSerializer):
    class Meta: #Configuration class - Tells DRF which model and which fields to use
        model = Student 
        fields = "__all__" #Includes all model fields:id,name,branch

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Employee 
        fields = "__all__"