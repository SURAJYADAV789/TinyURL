from django.db import models

# Create your models here.

class ShortURL(models.Model):
    long_url = models.TextField()
    short_url = models.CharField(max_length=10, unique=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.short_url   
