# These are the classes you need to implement
class DocVector(object):
    def __init__(self, vocab_length: int, doc: list[int]) -> None:
        """Store a document using a list the size of the vocabulary.

        Args:
            vocab_length (int): the size of the vocabulary
            doc (list[int]): a list of token IDs that represent a document
        """

        # index is the token (ID), and its value represents the frequency
        self.vector = [0] * vocab_length

        for i in doc:
            self.vector[i] += 1
        
        def getMagnitude(vector: list[int]):
            total = 0
            for num in vector:
                total += num ** 2
            return total ** (0.5)

        # this is the magnitude
        self.length = getMagnitude(self.vector)

    def get_count(self, token: int) -> int:
        """Get how frequently a given token appeared in the document.

        Args:
            token (int): the token ID

        Returns:
            int: the frequency of the token
        """
        if token >= 0 and token < len(self.vector):
            return self.vector[token]
        
        return 0

    def cosine_similarity(self, other: "DocVector") -> float:
        """Compare two documents of the same object type.

        Args:
            other (DocVector): the other document, also represented by this class you are defining

        Returns:
            float: the cosine similarity of the two documents
        """
        new_vector = [0] * len(self.vector)
        
        if not self.length or not other.length:
            return 0

        for index, (i, j) in enumerate(zip(self.vector, other.vector)):
            new_vector[index] = i * j

        return sum(new_vector)/(self.length * other.length)

class DocSparse(object):
    def __init__(self, doc: list[int]) -> None:
        """Store a document using a list, with tuples (token ID, count) for just the tokens in this document

        Args:
            doc (list[int]): a list of token IDs that represent a document
        """
        doc.sort()
        self.vector = {}

        for token in doc:
            if token in self.vector:
                self.vector[token] += 1
            else:
                self.vector[token] = 1
        
        self.sparseVector = []
        for key, value in self.vector.items():
            self.sparseVector.append((key, value))
        
        # sort by vector token
        self.sparseVector.sort(key=lambda x: x[0])

        # calculate length
        total_squared_mag = 0
        for pair in self.sparseVector:
            total_squared_mag += (pair[1] ** 2)
        
        self.length = total_squared_mag ** 0.5 

    def get_count(self, token: int) -> int:
        """Get how frequently a given token appeared in the document.

        Args:
            token (int): the token ID

        Returns:
            int: the frequency of the token
        """
        
        for pair in self.sparseVector:
            if token == pair[0]:
                return pair[1]

        return 0

    def cosine_similarity(self, other: "DocSparse") -> float:
        """Compare two documents of the same object type.

        Args:
            other (DocSparse): the other document, also represented by this class you are defining

        Returns:
            float: the cosine similarity of the two documents
        """

        dot_product = 0
        ptr1 = 0
        ptr2 = 0
        
        while ptr1 < len(self.sparseVector) and ptr2 < len(other.sparseVector):
            # if 1 overruns it means that those tokens aren't in the other one
            pair1: list[int] = self.sparseVector[ptr1]
            pair2: list[int] = other.sparseVector[ptr2]
            
            if pair1[0] == pair2[0]:
                # calculate and move both forward
                dot_product += pair1[1] * pair2[1]
                ptr1 += 1
                ptr2 += 1
            elif pair1[0] > pair2[0]:
                # move the 2nd ptw forwards
                ptr2 += 1
            elif pair1[0] < pair2[0]:
                # move ptr 1 forwards
                ptr1 += 1
            else:
                # die
                return 0 
        
        return dot_product / (self.length * other.length)

class DocDict(object):
    def __init__(self, doc: list[int]) -> None:
        """Store a document using a dictionary with token IDs as keys and counts as values.

        Args:
            doc (list[int]): a list of token IDs that represent a document
        """
        self.vector = {}

        for token in doc:
            if token in self.vector:
                self.vector[token] += 1
            else:
                self.vector[token] = 1
        
        sq = 0
        # loop through frrquencies
        for val in self.vector.values():
            sq += val ** 2
        self.length = sq ** (0.5)

    def get_count(self, token: int) -> int:
        """Get how frequently a given token appeared in the document.

        Args:
            token (int): the token ID

        Returns:
            int: the frequency of the token
        """
        
        return self.vector[token] if token in self.vector else 0

    def cosine_similarity(self, other: "DocDict") -> float:
        """Compare two documents of the same object type.

        Args:
            other (DocDict): the other document, also represented by this class you are defining

        Returns:
            float: the cosine similarity of the two documents
        """

        # 1. get common keys
        common_tokens = set(self.vector.keys()).intersection(set(other.vector.keys()))

        # 2. iterate and get the dot product with common tokens
        dot_product = 0
        for token in common_tokens:
            dot_product += self.vector[token] * other.vector[token]
        
        return dot_product/(self.length * other.length)


doc1 = [0, 1, 2, 1, 1, 2, 3, 1, 1, 2, 2, 3, 3, 3, 1, 1, 1, 1]
doc2 = [0, 2, 3, 1, 3, 4, 5, 1, 2, 3, 2, 2, 1, 1, 1, 1, 1, 1]
not_similar = [7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7]
sparse1 = DocSparse(doc1)
sparse2 = DocSparse(doc2)
vec1 = DocVector(4, doc1)
vec2 = DocVector(6, doc2)
# print(sparse1.get_count(2))
print(sparse1.cosine_similarity(sparse2))
print(vec1.cosine_similarity(vec2))
