from django.db import models
from django.contrib.auth.models import User

class Community(models.Model):
    name = models.CharField(max_length=100)
    admin = models.ForeignKey(User, on_delete=models.CASCADE, related_name='admin_of')

class Book(models.Model):
    community = models.ForeignKey(Community, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField()
    contributor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

class BorrowRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrowed_on = models.DateTimeField(auto_now_add=True)
    returned_on = models.DateTimeField(null=True, blank=True)
    gems_earned = models.IntegerField(default=0)

class GemReward(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    gems = models.IntegerField(default=0)
    reason = models.CharField(max_length=255)