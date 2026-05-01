from django.db import models

class task(models.Model):

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    priority=models.CharField(default='low')
    completed=models.BooleanField(default=False)
    
