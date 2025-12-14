import requests
from bs4 import BeautifulSoup

#url = 'https://utahgunexchange.com/'  # website to eventually be scraped
url = 'https://www.loveandlemons.com/'# url to be scraped
object = requests.get(url) 


if object.status_code == 200: # verify url was pulled correctly
    print(object.text)
else: 
    print(f"Failed to retrieve object, status code: {object.status_code}")
    exit()
    
    
soup = BeautifulSoup(object.content, "html.parser") # parse the content with BeautifulSoup
