from seedr import SeedrAPI
from pprint import pprint
from vlc_media import vlc_media
import time

class seedr_backend():

    def __init__(self,mailid,password):
        try :
            self.seedr = SeedrAPI(email=mailid,password=password)
        except Exception as e:
            pprint("Couldn't intialize client : ",e)
    
    def add_torrent(self,magnet_url):
        try:
            self.seedr.add_torrent(magnet_url)
        except Exception as e:
            pprint("Couldn't add torrent : ",e)
    
    def get_root_dir(self):
        drive = self.seedr.get_drive()
        return drive['folder_id']
    
    
    def get_child_dir(self):
        root = self.get_root_dir()
        root_dir_details = self.seedr.get_folder(root)
        return root_dir_details["folders"][0]["id"]
    
    def file_info(self):
        file_info = self.seedr.get_folder(self.get_child_dir())
        try :
            for i in file_info['files']:
                if i['name'].endswith(".mp4") or i['name'].endswith(".mkv"):
                    return self.seedr.get_file(i['folder_file_id'])["url"]
        except Exception as e:
            print("unable to pull the url : ",e)

    def delete_folder(self):
        folder_id = str(self.get_child_dir())
        self.seedr.delete_folder(folder_id)

