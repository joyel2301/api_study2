from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
options = Options()
options.add_experimental_option("detach", True)

browser = webdriver.Chrome(options=options)
browser.get("https://news.naver.com/section/101")

title = browser.find_elements(By.CLASS_NAME, "sa_text_strong")

for i,title in enumerate(title,1):
    print(f"{i+1},{title.text}")