from django.db import models
from django.contrib.auth.models import User

class Reg(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.user.username
    
#chat

from django.db import models

class Conversation(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

class Message(models.Model):
    ROLE_CHOICES = (
        ('user', 'User'),
        ('ai', 'AI'),
    )
    
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Evaluation(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE)
    score = models.IntegerField()
    feedback = models.TextField()