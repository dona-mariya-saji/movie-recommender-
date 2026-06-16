movies = {
    "happy": {
        "comedy": ["Jumanji", "Mowgli", "Tarzan", "The Grand Budapest Hotel"],
        "romance": ["Titanic", "Crazy Stupid Love", "La La Land"],
    },
    "sad": {
        "comedy": ["Jumanji", "Mowgli", "Yes Man"],
        "thriller": ["Anaconda", "Gone Girl", "Shutter Island"],
    },
    "bored": {
        "thriller": ["Jurassic Park", "Anaconda", "Inception", "Interstellar"],
        "comedy": ["Jumanji", "Tarzan", "Knives Out"],
    },
    "stressed": {
        "romance": ["Titanic", "Notting Hill", "About Time"],
        "thriller": ["Spider-Man", "Avengers", "Harry Potter"],
    }
}

print("🎬 Welcome to Movie Recommender!")
print("----------------------------------")

mood = input("How are you feeling? (happy / sad / bored / stressed): ").lower()
genre = input("Pick a genre (comedy / romance / thriller): ").lower()

if mood in movies and genre in movies[mood]:
    print(f"\n🍿 Here are your movies for a {mood} {genre} night:\n")
    for i, movie in enumerate(movies[mood][genre], 1):
        print(f"{i}. {movie}")
else:
    print("\n😅 Hmm, no movies found for that combo. Try a different mood or genre!")