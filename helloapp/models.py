from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=30)
    mobile = models.CharField()
    email = models.EmailField()
    address = models.CharField()



# Create your models here.
    def __str__(self):
        return self.name
    
class Category(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title 

class Product(models.Model):
    title = models.CharField(max_length=200)
    details = models.TextField()
    price = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title 
