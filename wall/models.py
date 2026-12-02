from django.db import models

# Create your models here.
class Message(models.Model):
    name = models.CharField("姓名", max_length=48)
    content = models.TextField("内容")
    created_at = models.DateTimeField("发布时间", auto_now_add=True)

    def __str__(self):
        return f"{self.name}: {self.content[:20]}"

