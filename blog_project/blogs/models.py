from django.db import models

# Create your models here.
class BlogModel(models.Model):
  CATEGORY_TYPES = [
    ('Educational', 'Educational'),
    ('Technologies', 'Technologies'),
    ('Sports', 'Sports'),
  ]
  title = models.CharField(max_length=200, null=True)
  author_name = models.CharField(max_length=100, null=True)
  content = models.TextField(max_length=1000, null=True)
  category = models.CharField(choices=CATEGORY_TYPES, max_length=20, null=True)
  blog_image = models.ImageField(upload_to='media/blogs', null=True)
  publish_date = models.DateField(null=True, blank=True)
  created_at = models.DateField(auto_now_add=True, null=True)

  def __str__(self):
    return f'{self.title}'