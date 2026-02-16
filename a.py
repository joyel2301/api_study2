import requests
from bs4 import BeautifulSoup

url = "https://land.naver.com/"
res = requests.get(url)
res.encoding = 'utf-8'
soup = BeautifulSoup(res.text, 'lxml')

# print(soup.title.text)
# print(soup.a.text)
# print(soup.a.attrs)
# print(soup.a["href"])
# print(soup.find(attrs={"class":"tit_box"}))
al = soup.find_all("li", class_="item_area")
# print(al)

for i in al:
    a_tag = i.find_all('a')
    for j in a_tag:
        print(j.text)