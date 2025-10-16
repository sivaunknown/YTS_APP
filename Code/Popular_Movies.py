import requests
from Movies import Movies
from bs4 import BeautifulSoup

class Popular_Movies():

    def __init__(self):
        self.pop_watch = []
        self.img = []
        self.title = []
        self.links = []

    def request_yts(self,url : str) -> BeautifulSoup:
        response = requests.get(url)
        soup = BeautifulSoup(response.text,'html.parser')
        return soup
    
    def list_popular_downloads(self,url : str):
        print("log : trying to list popular downloads...")
        soup = self.request_yts(url)
        print("log : getting images...")
        img_tag = soup.find_all('img',class_='img-responsive')
        print("log : getting titles and links")
        a_tag = soup.find_all('a',class_='browse-movie-title')

        for i in a_tag:
            if i['href'].startswith('https://en.yts-official.mx/movies/'):
                self.title.append(str(i.string))
                self.links.append(str(i['href']))
            
        for i in img_tag:
            if i['src'].startswith('https://en.yts-official.mx/movies/poster/'):
                self.img.append(i['src'])
        
        for i in range(len(self.title)):
            print("log : Creating a movie object...")
            pop_mov = Movies(self.title[i],"","",self.links[i],self.img[i])
            self.pop_watch.append(pop_mov)

        print("log : returning popular downloads..")
        return self.pop_watch
