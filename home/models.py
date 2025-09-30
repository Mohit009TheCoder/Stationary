from django.db import models
#MAKEMIGRATION -> create changes and store in a file
#MIGRATE -> apply the pending changes created by makemigrations
# Create your models here.

from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True, null=True)  # optional
    desc = models.TextField()
    date = models.DateTimeField()

    def __str__(self):
        return self.name
    
