from math import exp

def predict_word_and_dist(vector_dictionary: list[list[float]], matrix: list[list[float]], words: list[int]) -> tuple[int, float, list[float]]:
    """Predict a word given its context.

    Args:
        vector_dictionary (list[list[float]]): the vectors for each word in the vocabulary
        matrix (list[list[float]]): the weight matrix, arranged so that there are |vocab| vectors, all the same length
        words (list[int]): the token IDs for the words/tokens in the document

    Returns:
        tuple[int, float, list[float]]: A tuple containing the ID of the highest probability word, the probability of that word, and the distribution of probabilities
    """
    def dot_product(list1: list[float], list2: list[float]) -> float:
        return sum(val1 * val2 for val1, val2 in zip(list1, list2)) if list1 and list2 else 0

    def normalise(vector: list[float]) -> list[float]:
        returned = []
        denominator = sum(exp(i) for i in vector)

        for val in vector:
            returned.append(exp(val) / denominator)
        
        return returned
    
    # maps context vectors to the original words

    context_vectors = [vector_dictionary[i] for i in words]

    # compute the average of the vectors to multiply
    average_vector = []
    for i in range(len(context_vectors[0])):
        s = 0
        for vector in context_vectors:
            s += vector[i]
        average_vector.append(s / len(context_vectors))
    
    # matrix multiply
    scores = []
    for _, row in enumerate(matrix):
        scores.append(dot_product(average_vector, row))
    
    # softmax normalise
    scores = normalise(scores)

    # get maximum token
    max_i = 0
    max_val = 0
    for i, val in enumerate(scores):
        if val > max_val:
            max_val = val
            max_i = i
    
    
    return max_i, max(scores), scores

'''
Inputs:

vector_dictionary = [[1, 1], [0, 0.2], [1.1, 1.2]]
matrix = [[1.2, 1.2], [1, 0.9], [1.1, 1.01]]
words = [0, 1] # These are the context words that you need to use to guess the missing word

Output:
(0, 0.3839470563421029, [0.3839470563421029, 0.2901809427631469, 0.3258720008947502])

'''

print(predict_word_and_dist(
     [[1, 1], [0, 0.2], [1.1, 1.2]],
     [[1.2, 1.2], [1, 0.9], [1.1, 1.01]],
     [0, 1]
))