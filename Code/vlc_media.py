import subprocess
from pprint import pprint

class vlc_media():

    def __init__(self):

        self.path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
        self.process = None

    def play_video(self,url):
        try :
            self.process = subprocess.Popen([self.path,url])
        except Exception as e:
            pprint("Error while playing the video : ",e)

    def check_process(self):
        result = False
        while True:
            if self.process.poll() is not None:
                result = True
                break
        return result