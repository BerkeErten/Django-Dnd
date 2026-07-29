from django.db import models

class BaseItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    weight = models.IntegerField()
    value = models.IntegerField()
    rarity = models.CharField(max_length=100)
    
    class Meta:
        abstract = True
        
    def use(self, character):
        raise NotImplementedError("Subclasses must implement this method")
    def get_stats(self):
        raise NotImplementedError("Subclasses must implement this method")
    
class Weapon(BaseItem):
    damage = models.IntegerField()
    damage_type = models.CharField(max_length=100)
    damage_dice = models.CharField(max_length=100)
    
    def use(self, character):
        return f"{character.name} uses {self.name} to attack for {self.damage} damage"
    def get_stats(self):
        return f"Damage: {self.damage} {self.damage_type} {self.damage_dice}"
    
class Armor(BaseItem):
    armor_class = models.IntegerField()
    armor_type = models.CharField(max_length=100)
    armor_dice = models.CharField(max_length=100)
    
    def use(self, character):
        return f"{character.name} uses {self.name} to defend for {self.armor_class} armor class"