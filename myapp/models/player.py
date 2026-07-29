from django.db import models

class Player(models.Model):
    name = models.CharField(max_length=100)
    characters = models.ManyToManyField('Character', through='PlayerCharacter')

    
    
    
    def __str__(self):
        return self.name
    