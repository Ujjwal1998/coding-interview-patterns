INPUT = ["word", "sword", "drow", "rowd", "iced", "dice"]
OUTPUT = [['word', 'drow', 'rowd'], ['sword'], ['iced', 'dice']]

def group_anagrams(strs):
    map = {}
    for word in strs:
        alphabets = [0] * 26
        for char in word:
            index = ord(char) - ord('a')
            alphabets[index] += 1
        alphabets = tuple(alphabets)
        if alphabets in map:
            map[alphabets].append(word)
        else:








            map[alphabets] = [word]
    return map
print(group_anagrams(INPUT))
print(list(group_anagrams(INPUT).values()) == OUTPUT)

#TC: O(N * K)
