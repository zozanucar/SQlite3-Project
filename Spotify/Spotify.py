import sqlite3



class MySong():
    def __init__(self,name,singer,category,time):
        self.name=name
        self.singer=singer
        self.category=category
        self.time=time

    def __str__(self):
        return "Song name: {}\nSinger: {}\nCategory: {}\nTime: {}\n".format(self.name,self.singer,self.category,self.time)

class Spotify():
    def __init__(self):
        self.get_connect()

    def get_connect(self):
        self.cont=sqlite3.connect("Spotify.db")
        self.cursor=self.cont.cursor()
        query="Create Table if not exists songs(name TEXT,singer TEXT, category TEXT, time FLOAT)"
        self.cursor.execute(query)
        self.cont.commit()

    def cut_connnect(self):
        self.cont.close()

    def show_songs(self):
        query="Select* from songs"
        self.cursor.execute(query)
        songs=self.cursor.fetchall()
        if len(songs)==0:
            print("Spotfy is empty!")
        else:
            for i in songs:
                new_song=MySong(i[0],i[1],i[2],i[3])
                print(new_song)

    def Song_inquiry(self,name):
        query="Select* from songs where name=?"
        self.cursor.execute(query,(name,))
        data=self.cursor.fetchall()

        if (len(data)==0):
            print("There is no such song! ")
        else:
            song=MySong(data[0][0],data[0][1],data[0][2],data[0][3])
            print(song)

    def add_song(self,song):
        query="Insert into songs(name,singer,category,time) values(?,?,?,?)"
        self.cursor.execute(query,(song.name,song.singer,song.category,song.time))
        self.cont.commit()

    def delete_song(self,name):
        query="delete from songs where name=?"
        self.cursor.execute(query,(name,))
        self.cont.commit()

    def total_time(self):
        query = "Select SUM(time) from songs"
        self.cursor.execute(query)
        total = self.cursor.fetchone()[0]

        if total is None:
            print("There is no such song!")
        else:
            print(f"Total time of all songs: {total} minutes")