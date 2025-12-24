from Spotify import *
print("""**********************
Options:
1.Show the Songs
2.Query the Songs
3.Add song
4.Delete song
5.Show the Total time of the songs

Imput 'q' for to exit
***********************
""")
spotify=Spotify()
while True:
    option=input("Enter your option: ")
    print("\n")
    if (option=="q"):
        spotify.cut_connnect()
        print("Exit program")
        break

    elif(option=="1"):
        spotify.show_songs()

    elif(option=="2"):
        name=input("Enter the name of song: ")
        spotify.Song_inquiry(name)

    elif(option=="3"):
        name = input("Name: ")
        singer = input("Singer: ")
        category = input("Category: ")
        time = float(input("Time: "))
        new_song = MySong(name, singer,category, time)
        spotify.add_song(new_song)
        print("Song added successfully!")

    elif(option=="4"):
        name=input("Enter the song you want to delete: ")
        spotify.delete_song(name)
        print("Song deleted successfully!")

    elif(option=="5"):
        spotify.total_time()

