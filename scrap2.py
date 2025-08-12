import requests
from bs4 import BeautifulSoup
from faker import Faker

url="https://demo.crocoblock.com/rentgo-new/"
fake=Faker()
name_page= base_name = fake.company().replace(" ", "").lower()
response = requests.get(url)
response.encoding = response.apparent_encoding

if response.status_code == 200:
    html = response.text
    f=open(f'{name_page}.html','w')
    f.write(html)
    f.close()
    soup = BeautifulSoup(html,"html5lib")
    soup.find("div").text
else:
    print('error',response.status_code)

print('fin')