import customtkinter
from Search_Movie import Search_Movie
import time
from vlc_media import vlc_media
import tkinter.messagebox as msg


class Main_YTS(customtkinter.CTkToplevel):

    def __init__(self):
        super().__init__()
        self.geometry("800x600")
        self.title("YTS App")
        self.after(200,lambda: self.iconbitmap('icon.ico'))
        # Configure main grid: 2 rows (top frame + results), 1 column
        self.grid_rowconfigure(1, weight=1)  # Make results row expandable
        self.grid_columnconfigure(0, weight=1)

        # Frame for search bar + button
        self.top_frame = customtkinter.CTkFrame(self)
        self.top_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        self.top_frame.grid_columnconfigure(0, weight=1)  # search bar expands
        self.top_frame.grid_columnconfigure(1, weight=0)  # button fixed size

        # Frame for search results (dynamic content)
        self.results_frame = customtkinter.CTkFrame(self)
        self.results_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        self.results_frame.grid_columnconfigure(0, weight=1)

        self.seedr_obj = None

    def set_seedr(self,seedr_obj):
        self.seedr_obj = seedr_obj

    def add_search_bar(self):
        self.search_bar = customtkinter.CTkEntry(
            self.top_frame,
            placeholder_text="What do you want to watch?..",
            width=400
        )
        self.search_bar.grid(row=0, column=0, sticky="ew", padx=(0,10))  # right padding for spacing

    def add_search_button(self):
        self.search_button = customtkinter.CTkButton(
            self.top_frame,
            text="Search",
            fg_color="green",
            command=self.search_action
        )
        self.search_button.grid(row=0, column=1)

    def stream(self,magnet):
        try :
            print("log : adding torrent to the queue...")
            self.seedr_obj.add_torrent(magnet)
            print("log : seeding time..")
            time.sleep(6)
            print("log : getting file info")
            stream_url = self.seedr_obj.file_info()
            print("playing video...")
            vlc = vlc_media()
            vlc.play_video(stream_url)
            if vlc.check_process() is True:
                print("closing video... and deleting folder..")
                self.seedr_obj.delete_folder()
        except IndexError as i :
            max_space = self.seedr_obj.seedr.get_drive()
            msg.showwarning("File larger than the current space..",str(max_space['space_max'])+" KB you have and trying to add a file more than that..")

    def search_action(self):
    # Clear previous results
        for widget in self.results_frame.winfo_children():
            widget.destroy()

        # ✅ Create a NEW instance for each search (no stale data)
        search_instance = Search_Movie("https://en.yts-official.mx/movies/")
        results = search_instance.search(self.search_bar.get())

        if len(results) == 0:
            msg.showinfo("No Results found..","The respective movie is not available or there might be a format issue use (Movie+year)")

        for i, movie in enumerate(results):
            card = customtkinter.CTkFrame(self.results_frame, corner_radius=10)
            card.grid(row=i, column=0, pady=10, sticky="ew", padx=5)
            card.grid_columnconfigure(0, weight=1)
            
            parts = movie.title.replace("Download ", "").replace(" Magnet", "").rsplit(" ", 1)
            name = parts[0]   # The Batman
            quality = parts[1]  # 1080p

            title_label = customtkinter.CTkLabel(card, text=f"🎬 Title: {name}", font=("Arial", 16, "bold"))
            title_label.grid(row=0, column=0, sticky="w", padx=10, pady=(5, 0))

            quality_label = customtkinter.CTkLabel(card, text=f"📺 Quality: {quality}", font=("Arial", 14))
            quality_label.grid(row=1, column=0, sticky="w", padx=10, pady=(0, 5))

            self.Stream_button = customtkinter.CTkButton(
                card,
                text="Stream online",
                command=lambda m=movie: self.stream(m.magnet),
                fg_color="green"
            )
            self.Stream_button.grid(row=0, column=1, rowspan=2, padx=10, pady=10)

    def on_close(self, login_window):
        self.destroy()
        login_window.destroy()

    def run_app(self,other):
        self.add_search_bar()
        self.add_search_button()
        self.protocol("WM_DELETE_WINDOW", lambda: self.on_close(other))


#if __name__ == "__main__":
#    app = Main_YTS()
#    app.add_search_bar()
#    app.add_search_button()
#    app.mainloop()