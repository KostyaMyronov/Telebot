import requests
from bs4 import BeautifulSoup as Bs

url = 'https://minfin.com.ua/currency/'
response = requests.get(url)

text = Bs(response.content, 'html.parser')

print(text)