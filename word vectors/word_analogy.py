# This is the function you need to implement
def word_analogy(vector_dictionary: list[list[float]], word1: int, word2: int, word3: int) -> tuple[float, int]:
    """Predict a word given its context.

    Args:
        vector_dictionary (list[list[float]]): the vectors for each word in the vocabulary
        word1 (int): the first word in the equation
        word2 (int): the second word in the equation
        word3 (int): the third word in the equation

    Returns:
         tuple[float, int]: A tuple containing the similarity of the closest answer and the token ID of that answer
    """
    def compute():
        nonlocal word1, word2, word3

        combined = []
        vec1 = vector_dictionary[word1]
        vec2 = vector_dictionary[word2]
        vec3 = vector_dictionary[word3]
        for num1, num2, num3 in zip(vec1, vec2, vec3):
            combined.append(num1 - num2 + num3)
        return combined
    
    def cosine_distance(vec1: list[float], vec2: list[float]) -> float:
        
        def magnitude(vector: list[float]) -> float:
            return sum(weight ** 2 for weight in vector) ** 0.5
        
        def dot_product(vec1: list[float], vec2: list[float]) -> float:
            return sum(weight1 * weight2 for weight1, weight2 in zip(vec1, vec2))
        
        return dot_product(vec1, vec2) / (magnitude(vec1) * magnitude(vec2))

    exclusions = [word1, word2, word3]
    query: list[float] = compute()
    

    min_cosine_distance = float('-inf')
    min_index = -1

    for index, vector in enumerate(vector_dictionary):
        if index in exclusions:
            continue
        distance = cosine_distance(query, vector)
        if distance > min_cosine_distance:
            min_cosine_distance = distance
            min_index = index
    
    return min_cosine_distance, min_index

print(word_analogy([[1, 1, 1], [0, 0, 1], [0, 1, 0], [1, 2, 0], [0, 1, 1]], 0, 1, 2))