from django.db import models

class SportsList(models.Model):
  nom = models.CharField(max_length=100)
  description = models.TextField(max_length=1000)
  
  def __str__(self):
    return self.nom
  
  
class Sports(models.Model):
  nom = models.CharField(max_length=100)
  description = models.TextField(max_length=1000)
  price = models.DecimalField(max_digits=10,decimal_places=2)
  thumbnail = models.ImageField(upload_to="sports", blank=True, null=True)
  
  def __str__(self):
    return self.nom