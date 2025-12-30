from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class category(models.Model):
    category_name=models.CharField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.category_name
status_choices=[('draft','Draft'),('published','Published')]
class articles(models.Model):
    title=models.CharField(max_length=10000)
    slug=models.SlugField(max_length=10000)
    short_description=models.TextField(max_length=100000)
    detail_descriptions=models.TextField(max_length=100000)
    author=models.ForeignKey(to=User,on_delete=models.CASCADE)
    category=models.ForeignKey(to=category,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    image=models.ImageField(upload_to='final/media')
    status=models.CharField(choices=status_choices)
    is_trending=models.BooleanField(default=False)



# class usermodel(models.Model):
#     user_name=models.CharField()
#     user_password=models.CharField()


# class registermodel(models.Model):
#     user_name=models.CharField()
#     email=models.EmailField()
#     password=models.CharField()
#     confirm_password=models.CharField()
   
