from django.db import models

# Create your models here.
class Post(models.Model):
    title=models.CharField(max_length=256)   
    content=models.TextField()        #suppports  too many lines
    author=models.ForeignKey("auth.user", on_delete=models.CASCADE)  #to associate with sysetm user we use auth.user
    created_at=models.DateTimeField(auto_now_add=True)  #sets date and time automatically at the time of creation/add
    updated_at=models.DateTimeField(auto_now=True)    #every time update sets time
    published_at=models.DateTimeField(null=True,blank=True) #you can set null 

    def __str__(self):
        return self.title
    

#published at => data means =>no null value
#published_at=> no data means=>nulll value

##1-1 relationship
#1 user can have only 1 profile=>1
#1 profile associated to only 1 user =>1
# oneToOneField()=> Any Model


## 1-m relationship
#1 user can add M post =>M
#1 post is associated to only 1 user=>1
# IN django use ForeignKey()=>use in many side model

##M-M relationship
#1 student can learn from M teachers=>M
#1 teacher can teach M students=>M
#ManyToManyField()=> Any Place
