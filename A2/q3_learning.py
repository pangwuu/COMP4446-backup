from A2.q1_model import CodeModel


def learn(question, answer, model: CodeModel, find_best_code):
    """Updates a model by predicting the SQL for a question and making a Perceptron update 

    Keyword arguments:
    question -- a string, the English question
    answer -- a string, the correct SQL query for this question 
    model -- a CodeModel, as defined in the Model question
    find_best_code -- a function, the one defined the Inference question
    """
    best_code = find_best_code(question, model)
    
    if best_code == answer:
        # do nothing
        return
    else:
        # add 1
        model.update(question, answer, 1)

        # subtract 1 from everything else?
        model.update(question, best_code, -1)

