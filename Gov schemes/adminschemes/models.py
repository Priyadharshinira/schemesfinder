from django.db import models
import datetime

class Scheme(models.Model):
    scheme_name = models.CharField(max_length=100)
    description = models.TextField(default="No description provided")
    eligibility = models.TextField(default="Eligibility not specified")
    date = models.DateField(default=datetime.date.today)  # Store as date object

    def __str__(self):
        return self.scheme_name
