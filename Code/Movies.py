class Movies():

    def __init__(self,title : str,quality : str,magnet : str,url : str,img : str):
        self.title = title
        self.quality = quality
        self.magnet = magnet
        self.url = url
        self.img = img
        print("log : Movie object created")