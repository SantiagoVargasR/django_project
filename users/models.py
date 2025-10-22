from django.db import models

# Create your models here.
class Project(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self): #SHOW THE NAME OF THE PROJECT INSTED OF ADMIN
        return self.name

class Task(models.Model):
    title = models.CharField(max_length=100)
    description= models.TextField()
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    done = models.BooleanField(default=False)
    
    def __str__(self):
            return self.title + ' - ' + self.project.name
        
class Drinks(models.Model):
    name_drink = models.CharField(max_length=100)
    price = models.FloatField()
    alcohol = models.BooleanField()
    
    def __str__(self):
         return self.name_drink