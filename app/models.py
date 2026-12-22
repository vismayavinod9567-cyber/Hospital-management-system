from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Appointment(models.Model):
    DEPARTMENT_CHOICES=(
        ("General Medicine","General Medicine"),
        ("Cardiology","Cardiology"),
        ("Dermatology","Dermatology"),
        ("Orthopedics","Orthopedics"),
        ("Pediatrics","Pediatrics")
    )
    STATUS_CHOICES=(
        ("Pending","Pending"),
        ("Confirmed","Confirmed"),
        ("Completed","Completed")
    )
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="user_appointment")
    patient_name=models.CharField(max_length=50,null=False,blank=False)
    doctor_name=models.CharField(max_length=50,null=False,blank=False)
    department=models.CharField(max_length=50,default=DEPARTMENT_CHOICES)
    appointment_date=models.DateField(auto_now_add=True)
    appointment_time=models.TimeField(auto_now_add=True)
    reason=models.TextField(max_length=150,null=False,blank=False)
    status=models.CharField(max_length=50,choices=STATUS_CHOICES,default="Pending")

    def __str__(self):
        return self.user.username
