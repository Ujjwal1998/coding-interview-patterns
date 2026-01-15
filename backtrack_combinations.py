def movie_combinations(categories):
    # If the input is empty, immediately return an empty answer array
    if len(categories) == 0:
        return []

    #  Mapping the categories to their corresponding movies
    movies = {
        "Family": ["Frozen", "Kung fu Panda", "Ice Age"],
        "Action": ["Iron Man", "Wonder Woman", "Avengers"],
        "Fantasy": ["Jumangi", "Lion King", "Tarzan"],
        "Comedy": ["Coco", "The Croods", "Vivi", "Pets"],
        "Horror": ["Oculus", "Sinister", "Insidious", "Annebelle"],
    }

    # Initiate backtracking with an empty path and starting index of 0
    res = []
    path = []

    def backtrack(index):
        print(res, "RESULT")
        print(path, "PATH")
        if index == len(categories):
            res.append(";".join(path))
            return
        for movie in movies.get(categories[index], []):
            path.append(movie)
            backtrack(index + 1)
            path.pop()

    backtrack(0)
    return res


movie_combinations(["Family", "Action"])
