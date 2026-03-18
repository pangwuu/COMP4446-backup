from collections import defaultdict

'''
{
    ('SELECT name FROM course ;', 'SELECT name FROM course ;'): 3,
    ('SELECT name FROM course ;', 'SELECT code FROM course ;'): 0,
    ('SELECT code FROM course ;', 'SELECT name FROM course ;'): 0,
    ('SELECT code FROM course ;', 'SELECT code FROM course ;'): 1
}
'''
# These are the functions you need to implement
def calculate_accuracy(confusion_matrix, labels) -> float:
    """Returns the accuracy based on the contents of a confusion matrix

    Keyword arguments:
    confusion_matrix -- a dictionary, as defined in the Confusion Matrix question
    labels -- a set of strings, all the possible labels
    """
    total_predictions = 0
    total_correct = 0
    for prediction in confusion_matrix:
        freq = confusion_matrix[prediction]
        if prediction[0] == prediction[1]:
            total_correct += freq
        total_predictions += freq
    
    if total_predictions == 0 and total_correct == 0:
        return 1.0
    
    return total_correct / total_predictions

def calculate_precision(confusion_matrix, labels) -> dict[str, float]:
    """Returns a dict containing the precision for each label based on the contents of a confusion matrix

    Keyword arguments:
    confusion_matrix -- a dictionary, as defined in the Confusion Matrix question
    labels -- a set of strings, all the possible labels
    """
    predicted_dict: dict[str, int] = defaultdict(int)
    correct_dict: dict[str, int] = defaultdict(int)
    
    for pair in confusion_matrix:
        predicted = pair[1]
        correct = pair[0]
        freq = confusion_matrix[pair]
        predicted_dict[predicted] += freq
        if predicted == correct:
            correct_dict[correct] += freq
    
    precision_dictionary = {}
    
    for word in predicted_dict:
        if predicted_dict[word] == 0:
            precision_dictionary[word] = 1.0
            continue
        precision_dictionary[word] = correct_dict[word] / predicted_dict[word]

    return precision_dictionary

def calculate_recall(confusion_matrix, labels):
    """Returns a dict containing the recall for each label based on the contents of a confusion matrix

    Keyword arguments:
    confusion_matrix -- a dictionary, as defined in the Confusion Matrix question
    labels -- a set of strings, all the possible labels
    """
    predicted_correct: dict[str, int] = defaultdict(int)
    correct_dict: dict[str, int] = defaultdict(int)
    
    for pair in confusion_matrix:
        predicted = pair[1]
        correct = pair[0]
        freq = confusion_matrix[pair]
        if predicted == correct:
            predicted_correct[predicted] += freq
            
        correct_dict[correct] += freq
    
    recall_dict = {}
    
    for word in predicted_correct:
        if correct_dict[word] == 0:
            recall_dict[word] = 1.0
            continue
        recall_dict[word] = predicted_correct[word] / correct_dict[word]

    return recall_dict

def calculate_macro_f1(confusion_matrix, labels):
    """Returns the Macro F-Score based on the contents of a confusion matrix

    Keyword arguments:
    confusion_matrix -- a dictionary, as defined in the Confusion Matrix question
    labels -- a set of strings, all the possible labels
    """
    # macro
    f_score_sum = 0
    f_score_count = 0

    precision_dict = calculate_precision(confusion_matrix, labels)
    recall_dict = calculate_recall(confusion_matrix, labels)

    for label in labels:
        precision = precision_dict[label]
        recall = recall_dict[label]
        if precision + recall == 0:
            micro_f = 1.0
        else:
            micro_f = (2 * precision * recall) / (precision + recall)
        f_score_sum += micro_f
        f_score_count += 1
    
    if f_score_count == 0:
        return 1.0
    
    return f_score_sum / f_score_count