from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    img_url = models.ImageField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)

#Contact model

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True) #ptional , tracks when 


def __str__(self):
    return self.title

class AboutUs(models.Model):
    content = models.TextField()
