from django.db import models


class Character(models.Model):
    player = models.ForeignKey('Player', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    level = models.IntegerField()
    experience = models.IntegerField()
    healthpoints = models.IntegerField()
    
class CharacterStats(models.Model):
    character = models.ForeignKey('Character', on_delete=models.CASCADE)
    strength = models.IntegerField()
    dexterity = models.IntegerField()
    intelligence = models.IntegerField()
    wisdom = models.IntegerField()
    constitution = models.IntegerField()
    charisma = models.IntegerField()
    speed = models.IntegerField()
    initiative = models.IntegerField()

class CharacterCurrency(models.Model):
    character = models.ForeignKey('Character', on_delete=models.CASCADE)
    gold = models.IntegerField()
    silver = models.IntegerField()
    copper = models.IntegerField()
    platinum = models.IntegerField()
    electrum = models.IntegerField()

class CharacterItem(models.Model):
    character = models.ForeignKey('Character', on_delete=models.CASCADE)
    