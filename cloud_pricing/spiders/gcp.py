'''import requests
from bs4 import BeautifulSoup
URL= "https://cloud.google.com/products/compute/pricing/general-purpose"
page = requests.get(URL)
soup = BeautifulSoup(page.content, "html.parser")
#print(soup.prettify())
#print(soup.find_all('a'))
#for link in soup.find_all('a'):
    #print(link.get('href'))
#print(soup.find("table",class_="nooFgd"))
#print(soup.find("title"))
#print(soup.find_all('table'))
tables = soup.find_all("table", class_="nooFgd")

for table in tables:
    for row in table.find_all("tr"):
        cols = row.find_all(["td", "th"])
        print([c.get_text(strip=True) for c in cols])'''