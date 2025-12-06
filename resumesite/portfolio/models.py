from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    bio = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    image = models.ImageField(upload_to='photos/', blank=True, null=True)

    skills = models.TextField(help_text="Comma-separated skills")
    experience = models.TextField(help_text="Previous jobs")
    education = models.TextField(help_text="Education details")

    def __str__(self):
        return self.name
