# For LLM
import random
class NakliLLm:
    def __init__(self):
        print('created')
    def predict(self,prompt):
        response_list = [
            'Some random text here',
            'here too, just trying not to being creative',
            'its just a dummy class bro'
        ]
        return {'respone': random.choice(response_list)}
    

llm = NakliLLm
llm.predict()

class NakliLLmPrompt:
    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables
    
    def format(self,input_dict):
        return self.template.format(**input_dict)
    
template = NakliLLmPrompt(
    template='write a poem about {topic}',
    input_variables=['topic']
)
template.format({'topic': 'Pakistan'})