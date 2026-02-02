import requests
from bs4 import BeautifulSoup
from datetime import datetime


url = 'https://english.onlinekhabar.com/category/lifestyle'
limit = 5

response = requests.get(url)
soup = BeautifulSoup(response.text, features='html.parser')


lifestyle = soup.find_all('div', class_='ok-news-post ltr-post')[:limit]
lifestyle_url = []

for each_update in lifestyle:
   content = each_update.find('div', class_='ok-post-contents')
   if content:
       a_tag = content.find('h2').find('a')
       if a_tag:
           lifestyle_url.append(a_tag['href'])

articles_data = []

for article_url in lifestyle_url:
   article_response = requests.get(article_url)
   article_soup = BeautifulSoup(article_response.text, features='html.parser')
  
   title = article_soup.find('div', class_='ok-post-header').find('h1').get_text(strip=True)
  
   content_paragraphs = article_soup.find('div', class_='post-content-wrap').find_all('p')
   content = '\n'.join(p.get_text(strip=True) for p in content_paragraphs)
  
   articles_data.append({
       'title': title,
       'content': content,
       'url': article_url,
       'scraped_at': datetime.now().isoformat()
   })


print(articles_data)



