import os
FILENAME = os.path.join(os.path.dirname(__file__), 'vectors-for-common-words.txt')

class Vector:
    def __init__(self, weights: list[float]) -> None:
        self.weights = weights
        self.magnitude = sum(weight ** 2 for weight in weights) ** 0.5
    
    def cosineSimilarity(self, other: 'Vector') -> float:
        dotProduct = sum(weight1 * weight2 for weight1, weight2 in zip(self.weights, other.weights))
        return dotProduct / (self.magnitude * other.magnitude)

def play_semantle():
    """Play an interactive game of Semantle."""
    ids_to_words: dict[int, str] = {}
    words_to_vectors: dict[str, Vector] = {}

    def readFile(fileName: str) -> None:
        nonlocal ids_to_words, words_to_vectors

        with open(fileName, 'r') as f:
            # process each line
            for line in f:
                split_line = line.split()
                word_id = int(split_line[0])
                word = split_line[1]
                raw_vector = [float(weight) for weight in split_line[2:]]
                
                # assume no duplicate IDs exist
                ids_to_words[word_id] = word
                vec = Vector(raw_vector)
                words_to_vectors[word] = vec
    
    readFile(FILENAME)

    targetWord = ''
    while True:
        number = input('Please provide a number:')
        try:
            number = int(number)
        except ValueError:
            print('Invalid number, try another')
            continue

        if number in ids_to_words:
            targetWord = ids_to_words[number]
            break
        print('Invalid number, try another')
    
    print('Please guess the word:')

    while True:
        guessed = input('Your guess: ').lower().strip()
        if guessed not in words_to_vectors:
            print('Word not present')
            continue
        else:
            chosen_word_vector = words_to_vectors[guessed]
            similarity = chosen_word_vector.cosineSimilarity(words_to_vectors[targetWord])
            if guessed == targetWord:
                print('You win!')
                return
                
            print(f'Cosine similarity to target word: {similarity}')

