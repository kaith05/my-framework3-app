from django.contrib import admin
from django.urls import path
from news.views import scrape_news, article_list # 👈 article_listを追加

urlpatterns = [
    path('admin/', admin.site.urls),
    path('scrape/', scrape_news),
    path('', article_list), # 👈 ここを空っぽ「''」にすることで、トップページで一覧が見れるようになります！
]