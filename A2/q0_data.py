import json

def read_data(filename: str):
    """Read the data from a json file.

    Keyword arguments:
    filename -- the name of a json file

    Assume the file is not that large
    """

    
    with open(filename, 'r') as jsonFile:
        raw_text = jsonFile.read()
    
    lines = json.loads(raw_text)
    
    dictionary = {'train': [], 'dev': [], 'test': []}
    all_queries = set()

    # print(lines)
    for example in lines:
        
        name = example['data']
        # append the tuple
        dictionary[name].append((example['question'], example['sql']))
        all_queries.add(example['sql'])
    

    return (dictionary, all_queries)

if __name__ == '__main__':
    print(read_data('data.q0_data.sample.json'))
