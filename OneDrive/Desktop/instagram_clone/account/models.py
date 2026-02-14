from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    profile_pic = models.ImageField(upload_to="profiles/", default="profiles/default.png")
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.user.username

    def followers_count(self):
        return self.user.followers.count()

    def following_count(self):
        return self.user.following.count()

