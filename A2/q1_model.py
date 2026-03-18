# This is the class you need to implement
class CodeModel:
    def __init__(self, labels, training_data):
        """Prepare the class member variables.
        Save the labels in self.labels and initialise all the weights to 0.

        Keyword arguments:
        labels -- a set of strings, each string is one SQL query
        training_data -- a list, each item is a tuple containing a question and an SQL query

        ('What are all the courses ?', 'SELECT name FROM course ;'),
		('What are all the course codes ?', 'SELECT code FROM course ;')
        """
        
        self.labels = labels

        weights = {}
        for item in training_data:
            question = item[0]

            for word in question.split():
                for sql in self.labels:
                    weights[(word, sql)] = 0
        
        self.weights = weights
        
    
    def get_features(self, question, label):
        """Produce a list of features for a specific question and label.
        
        Keyword arguments:
        question -- a string, an English question
        label -- a string, an SQL query
        """

        features = []
        for word in question.split():
            features.append((word, label))
        
        return features
        
    def get_score(self, question, label):
        """Calculate the model's score for a question, label pair.
        
        Keyword arguments:
        question -- a string, an English question
        label -- a string, an SQL query
        """

        features = self.get_features(question, label)

        sum = 0
        for feature in features:
            if feature in self.weights:
                sum += self.weights[feature]
        
        return sum

    def update(self, question, label, change):
        """Modify the model.
        Changes all weights for features for the (question, SQL query) pair by the amount indicated.

        Keyword arguments:
        question -- a string, an English question
        label -- a string, an SQL query
        change -- an integer, how much to change the weights
        """
        features = self.get_features(question, label)

        for feature in features:
            if feature in self.weights:
                self.weights[feature] += change

if __name__ == '__main__':
    codeModel = CodeModel('Please list courses', [
        ('What are all the courses ?', 'SELECT name FROM course ;'),
		('What are all the course codes ?', 'SELECT code FROM course ;')
        ])
    