from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from datetime import date



class User(AbstractUser):
   username = models.CharField(max_length = 50, blank = True, null = True)
   email = models.EmailField(unique = True)
   native_name = models.CharField(max_length = 5)
   phone_no = models.CharField(max_length = 20)
   first_name = models.CharField(max_length = 10)
   last_name = models.CharField(max_length = 10)
   cv_count = models.PositiveIntegerField(default=0)  # New field
   company_name = models.CharField(max_length=50,null=True,blank=True)
   resume_logo = models.ImageField(upload_to ='uploads/',null=True,blank=True)
   USERNAME_FIELD = 'email'
   REQUIRED_FIELDS = ['first_name', 'last_name','username']
    
   def __str__(self):
       return "{}".format(self.username)


class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    address = models.TextField()
    phone_number = models.CharField(max_length=50)
    education = models.TextField()
    experience = models.TextField()
    skills = models.TextField()
    date_of_birth = models.CharField(max_length=50)
    languages = models.CharField(max_length=200,null=True)
    training = models.TextField(null=True)
    my_date_field = models.DateTimeField(auto_now=True)
  
    

    def __str__(self):
        return self.user.username

SUBSCRIPTION_CHOICES = (
        ('Starter', 'Starter version (free)'),
        ('Essential', 'Essential'),
        ('Pro', 'Pro'),
        ('Ultimate', 'Ultimate'),
    )
class StripeCustomer(models.Model):
    # id = models.IntegerField(primary_key=True)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    # stripeCustomerId = models.IntegerField()
    # stripeSubscriptionId = models.IntegerField()
    planname = models.CharField(max_length=20, choices=SUBSCRIPTION_CHOICES)
    start_date = models.DateTimeField(auto_now_add=True)
    end_date = models.DateTimeField()
    cv_limit = models.IntegerField(default=0)

