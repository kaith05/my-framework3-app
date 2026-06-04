import requests
from bs4 import BeautifulSoup
from django.shortcuts import render
from django.http import HttpResponse
from .models import NewsArticle  # 👈 さっき作ったデータベースの設計図を読み込む

def scrape_news(request):
    # スクレイピング対象のサイト（今回は練習用ダミーサイト）
    url = 'https://example.com'
    
    try:
        response = requests.get(url)
        response.encoding = response.apparent_encoding
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 1. サイトからタイトルとURLを取得する
        site_title = soup.find('title').text
        site_url = url
        
        # 2. 【重要】データベースにデータを保存する！
        # すでに同じURLのデータがないかチェックして、なければ保存します
        article, created = NewsArticle.objects.get_or_create(
            url=site_url,
            defaults={'title': site_title}
        )
        
        if created:
            return HttpResponse(f"【大成功】新着記事をデータベースに保存しました！：{site_title}")
        else:
            return HttpResponse(f"【確認】「{site_title}」はすでにデータベースに保存されています（重複防止）。")
        
    except Exception as e:
        return HttpResponse(f"エラーが発生しました: {e}")
    # 👇 ファイルの一番下にこれを書き足す！
def article_list(request):
    # データベースから保存されている記事をすべて取得する
    articles = NewsArticle.objects.all().order_by('-created_at')
    # 一覧画面（HTML）にデータを送る
    return render(request, 'news/article_list.html', {'articles': articles})