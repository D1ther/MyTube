from django.db import models

class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=32)

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
    
    
    def __str__(self):
        return self.username