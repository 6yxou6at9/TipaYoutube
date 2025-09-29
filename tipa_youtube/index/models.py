from django.db import models

# Create your models here.

class Category(models.Model):
    category_name = models.CharField(max_length=32)

    def __str__(self):
        return self.category_name

    class Meta:
        verbose_name_plural = "Категории"

class Video(models.Model):
    user_id = models.IntegerField()
    video_name = models.CharField(max_length=128)
    video_des = models.TextField()
    video_file = models.FileField(upload_to='media/videos/', )
    video_preview = models.ImageField(upload_to='media/images/', )
    video_category = models.ForeignKey(Category, on_delete=models.CASCADE)
    added_data = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.video_name

    class Meta:
        verbose_name_plural = "Видео"

