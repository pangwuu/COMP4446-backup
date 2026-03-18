
from q1_model import CodeModel

def find_best_code(question: str, model: CodeModel):
    """Predicts the SQL for a question by using a model to try all possible labels.

    Keyword arguments:
    question -- a string, the English question
    model -- a CodeModel, as defined in the Model question
    """
    
    max_score = -100
    maximums = []

    for label in model.labels:
        curr_score = model.get_score(question, label)
        if curr_score > max_score:
            max_score = curr_score
            maximums = []
            maximums = [(curr_score, label)]
        elif curr_score == max_score:
            maximums.append((curr_score, label))
    
    maximums.sort(key=lambda x: x[1])

    return maximums[0]
