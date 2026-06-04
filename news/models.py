from django.db import models

class NewsArticle(models.Model):
    title = models.CharField(max_length=255)  # 記事のタイトル（最大255文字）
    url = models.URLField()                   # 記事のURL
    created_at = models.DateTimeField(auto_now_add=True)  # 保存した日時

    def __str__(self):
        return self.title