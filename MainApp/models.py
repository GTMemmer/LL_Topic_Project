from django.db import models

# Create your models here.
class Topic(models.Model):
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now=True)

    def __str__(self):   #returns the text attribute when called in other files
        return self.text
    
#what are the two steps to migrate files? 
    #Save the file
    #1. make the migration file
    #2. then migrate the file itself.

#create super user: python3 manage.py createsuperuser, creates Username, email(optional), password

class Entry(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        return f"{self.text[:50]}..."