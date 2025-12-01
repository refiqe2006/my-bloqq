from django.db import models
from django.utils import timezone  # date_posted üçün lazımdır

class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    image = models.ImageField(upload_to='images/', default='default.jpg')  # default əlavə edildi
    date_posted = models.DateTimeField(default=timezone.now)  # əgər əvvəl yoxdusa əlavə edin

    def _str_(self):
        return self.title   