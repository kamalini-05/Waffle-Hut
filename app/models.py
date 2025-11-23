from django.db import models

class Order(models.Model):
    name = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    zip = models.CharField(max_length=6)
    place = models.CharField(max_length=100)
    waffle = models.CharField(max_length=100)
    quantity = models.IntegerField()
    total_price = models.FloatField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.waffle} ({self.quantity})"

class UserLogin(models.Model):
    username = models.CharField(max_length=20, unique=True)
    password = models.CharField(max_length=30)
    def __str__(self):
        return self.username