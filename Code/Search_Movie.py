import requests
from Movies import Movies
from bs4 import BeautifulSoup


class Search_Movie():

    def __init__(self,yts_url : str) -> None:
        self.quality = []
        self.magnet = []
        self.title = []
        self.results = []
        self.url = yts_url

    def request_yts(self,url : str) -> BeautifulSoup:
        response = requests.get(url)
        soup = BeautifulSoup(response.text,'html.parser')
        return soup
    
    def download_img(self,url:str,mov_name : str) -> None:
        if url.endswith("jpg") or url.endswith("png"):
            response = requests.get(url)
            with open(f'requests/src_img/{mov_name}.jpg','wb') as f:
              f.write(response.content)


    def search(self,mov_name : str) -> dict:

        print("log : Search started..")
        movie = mov_name.replace(" ","-")
        self.url += f'{movie}/'
        soup = self.request_yts(self.url)
        print("log : getting quality details..")
        torr_quality = soup.find_all('p',class_='quality-size')
        print("log : getting magnets...")
        torr_a = soup.find_all('a',class_='magnet-download download-torrent magnet')

        for i in torr_quality:
            if i.string.endswith('GB') or i.string.endswith('MB'):
                self.quality.append(str(i.string))


        for i in torr_a:
            if i['href'].startswith('magnet'):
                self.magnet.append(str(i['href']))
                self.title.append(str(i['title']))

        print("log : Creating a movie object...")
        for i in range(len(self.title)):
            mov_res = Movies(self.title[i],self.quality[i],self.magnet[i],"","")
            self.results.append(mov_res)

        print("log : returning results...")
        return self.results
