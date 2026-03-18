import json
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import numpy as np

def extract_from_file(fileName: str, messages: list[str], sender_labels: list[str], reciever_labels: list[str]) -> tuple:

    with open(fileName, 'r') as test:
        test_lines = test.readlines()
    
    for line in test_lines:
        full_line = json.loads(line)
        for message in full_line['messages']:
            messages.append(message)
        
        for label in full_line['sender_labels']:
            sender_labels.append(label)
        
        for label in full_line['receiver_labels']:
            reciever_labels.append(label)
    
    return messages, sender_labels, reciever_labels

training_msgs, training_labels, training_reciever_labels = extract_from_file('mod-train.jsonl', [], [], [])
validation_msgs, validation_labels, validation_reciever_labels = extract_from_file('mod-validation.jsonl', [], [], [])
test_msgs, test_labels, test_reciever_labels = extract_from_file('mod-test.jsonl', [], [], [])

text_clf = Pipeline([
    ('vect', CountVectorizer()),
    ('tfidf', TfidfTransformer()),
    ('clf', LogisticRegression()),
])

text_clf.fit(training_msgs, training_reciever_labels)

predicted_validation = text_clf.predict(validation_msgs)
print(f'Accuracy on validation data: {np.mean(predicted_validation == validation_labels)}')
print(classification_report(predicted_validation, validation_labels, zero_division=1))

# predicted_test = text_clf.predict(test_msgs)
# print(f'Accuracy on test data: {np.mean(predicted_test == test_labels)}')
# print(classification_report(test_labels, predicted_test, zero_division=1))