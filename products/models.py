from django.db import models

# Create your models here.

class News(models.Model):
    title = models.CharField(max_length=200)
    country = models.CharField(max_length=200)
    category = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    photo = models.ImageField(upload_to='news/', default = 'news/default_vector.jpg', blank = True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "New"
        verbose_name_plural = "News"
        ordering = ['-created_at']
        db_table = 'news'
