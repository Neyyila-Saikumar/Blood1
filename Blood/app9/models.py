from django.db import models

# Create your models here.

BLOOD_GROUPS = [('A+', 'A+'),('A-', 'A-'),
                ('B+', 'B+'),('B-', 'B-'),
                ('O+', 'O+'),('O-', 'O-'),
                ('AB+', 'AB+'),('AB-', 'AB-')]

class Blood_donors(models.Model):
    donor_id = models.IntegerField()
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    city = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    blood_group = models.CharField(max_length=4, choices=BLOOD_GROUPS)
    last_donation = models.DateField(null=True,blank=True)
    contact = models.IntegerField(primary_key=True)
    def __str__(self):
        return self.name

class Blood_request(models.Model):
    patient_name = models.CharField(max_length=20)
    blood_group = models.CharField(max_length=5)
    units = models.IntegerField()
    hospital = models.CharField(max_length=30)
    city = models.CharField(max_length=20)
    contact = models.IntegerField(primary_key=True)
    def __str__(self):
        return self.patient_name

