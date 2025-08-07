from django.db import models

# Create your models here.
class AdminUser(models.Model):
    userid = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)

    def _str_(self):
        return self.userid
    
class GeneralUser(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.email
