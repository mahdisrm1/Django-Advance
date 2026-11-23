from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse
# Create your models here
#getting user model
#User = get_user_model()
class Post (models.Model):
    image = models.ImageField(null=True,blank=True,upload_to='Post/')
    title = models.CharField(max_length=150)
    content = models.TextField()
    status = models.BooleanField()
    category = models.ForeignKey("Category",on_delete=models.SET_NULL,null=True)
    author = models.ForeignKey('accounts.Profile',on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    pubished_date = models.DateTimeField()


    def __str__(self):
        return self.title

    def get_snippet(self):
        return self.content[0:7]+"..."

    def get_absolute__api_url(self):
        return reverse("blog:api_v1:list-detail",kwargs={"pk":self.pk})
        

class Category (models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name