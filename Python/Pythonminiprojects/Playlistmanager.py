def add_song (Playlist , song):
    if song in Playlist:
        print("Song already existed in playlist")
    else:
        Playlist.append(song)
    return Playlist        
def view_playlist(Playlist):
    print("Available Songs")
    i = 0 
    while i< len(Playlist):
        print((i+1),".",Playlist[i])
        i = i + 1
def search_song (Playlist , song):
    if song in Playlist:
        print("Yes it is there found on the index",Playlist.index(song))
    else :
        print("Song does not exist in the playlist")   
def delete_song (Playlist , song ):
    if song in Playlist:
        Playlist.remove (song)
    else:
        print("Song do not exist in the playlist ")
    return Playlist
def sort_playlist (Playlist):
    Playlist.sort ()
    return Playlist        
def reverse_playlist (Playlist):
    Playlist.reverse ()
    return Playlist
def count_song (Playlist):
    c = len(Playlist)
    return c
print("PLAYLIST MANAGER")
Playlist = ["raabta","zaalima","phele bhi main","tu jaane na","o sathi"]
while True:
    print("Menu")
    print(" 1.Add song.\n 2.View song.\n 3.Search song.\n 4.Delete song.\n 5.Sort playlist.\n 6.Reverse playlist.\n 7.Count song.\n 8.Exit")
    num = int(input("Enter the suitable number for task you want perform"))
    if num == 1:
        song = input("Enter the song you want to add in playlist :")
        song = song.lower()
        Playlist = add_song(Playlist , song)
        print("Song added successfully")
    elif num == 2:
        view_playlist(Playlist)
    elif num == 3:
        song = input("Enter the song you want to search for")    
        song = song.lower ()
        search_song (Playlist , song)
    elif num == 4:
        song = input("Enter the song you want to delete from the playlist")
        song = song.lower ()
        Playlist = delete_song (Playlist , song)
        print("Song deleted successfully")
    elif num == 5:
        sort_playlist(Playlist)
        print("Playlist sorted successfully") 
    elif num == 6:
        reverse_playlist (Playlist)
        print("Playlist reversed successfully")
    elif num == 7:
        count = count_song(Playlist)
        print("Number of songs present in the list :",count)
    elif num == 8:
        break
    else:
        print("Enter the suitable number from the menu")    

