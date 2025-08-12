import requests
url=""

response = requests.get(url)

if response.status_code == 200:
    html = response.text
    f=open('recette.html','w')
    f.write(html)
    f.close()
else:
    print('error',response.status_code)

print('fin')