from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

class HelpOffer(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Користувач")
    title = models.CharField(max_length=200, verbose_name="Назва допомоги")
    description = models.TextField(verbose_name="Опис")
    contact_info = models.CharField(max_length=200, verbose_name="Контактна інформація")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")

    def __str__(self):
        return f"{self.title} — {self.user.username}"

class RequestHelp(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    is_helped = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class News(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField()
    image = models.ImageField(upload_to='news_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

