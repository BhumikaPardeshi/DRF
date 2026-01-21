from django.db import models

# Create your models here.
class Student(models.Model):
    student_id = models.CharField(max_length =10)
    name = models.CharField(max_length =50)
    branch = models.CharField(max_length =20)
    
    def __str__(self):
        return self.name #with this u will see the students name as object otherwise Student.object(1) will appear