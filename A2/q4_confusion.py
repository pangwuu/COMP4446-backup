# This is the function you need to implement
from A2.q1_model import CodeModel


def get_confusion_matrix(eval_data, model: CodeModel, find_best_code):
    """Creates a confusion matrix by predicting the SQL for a question and recording how the answer compares with the true answer 

    Keyword arguments:
    eval_data -- a list of tuples containing the English question and the true SQL query
    model -- a CodeModel, as defined in the Model question
    find_best_code -- a function, the one defined the Inference question

Input:
(
	[
		("What are all the courses ?", "SELECT name FROM course ;"),
		("What are all the course codes ?", "SELECT code FROM course ;"),
		("What are all the course names ?", "SELECT name FROM course ;"),
		("Please give me the names of courses .", "SELECT name FROM course ;")
	],
	[
		"SELECT name FROM course ;",
		"SELECT code FROM course ;",
		"SELECT name FROM course ;",
		"SELECT name FROM course ;"
	],
	{ "SELECT code FROM course ;", "SELECT name FROM course ;" }
)

Output:
{
    ('SELECT name FROM course ;', 'SELECT name FROM course ;'): 3,
    ('SELECT name FROM course ;', 'SELECT code FROM course ;'): 0,
    ('SELECT code FROM course ;', 'SELECT name FROM course ;'): 0,
    ('SELECT code FROM course ;', 'SELECT code FROM course ;'): 1
}
    """

    # get all possible tuples
    output_dict = {}
    for true_label in model.labels:
        for predicted_label in model.labels:
            output_dict[(true_label, predicted_label)] = 0

    for pair in eval_data:
        correct_answer = pair[1]
        best_code = find_best_code(pair[0], model)
        tup_key = (correct_answer, best_code)

        output_list.append(pair[1])
        output_list.append(pair[0])

        if tup_key in output_dict:
            output_dict[tup_key] += 1
        else:
            output_dict[tup_key] = 1
    
        
    return output_dict