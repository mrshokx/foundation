movies = {"Titanic": 195, "Avatar": 162, "Interstellar": 169, "The Irishman": 209}

kop=max(movies, key=movies.get)
print(f"Eng uzoq davom etgan kino: {kop} ({movies[kop]} daqiqa)")