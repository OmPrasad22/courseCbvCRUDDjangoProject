from django.db import models
from django.urls import reverse
from django.core import validators

# Create your models here.
class Course(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField()
    instructor = models.CharField(max_length=20)
    ratings = models.IntegerField(
        validators=[validators.MinValueValidator(0), validators.MaxValueValidator(5)]
    )
        


    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("Course_Detail", kwargs={'pk':self.pk})
