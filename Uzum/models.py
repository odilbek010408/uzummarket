from django.db import models

# Create your models here.
class Uzum(models.Model):
    img = models.ImageField(upload_to='images/', blank=True, null=True)
    narx = models.FloatField()
    eskinarh = models.FloatField()
    oyiga = models.CharField(max_length=255)
    tavsifi = models.TextField()
    name = models.CharField(max_length=255)
    aksiya = models.BooleanField(default=False)
    def __str__(self):
        return self.name    