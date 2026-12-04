#Prompt and replace

import pyinputplus as pyip

key_words = ['ADJECTIVE', 'NOUN', 'ADVERB', 'VERB']

blueprint_file = open('blueprint.txt')

blueprint_content = blueprint_file.read()

for key in key_words:
    while blueprint_content.find(key) != -1:
        if key in ['ADJECTIVE', 'ADVERB']:
            prompt_str = 'Enter an ' + key.lower() + ':\n'
        else:
            prompt_str = 'Enter a ' + key.lower() + ':\n'
        response = pyip.inputStr(prompt = prompt_str)
        blueprint_content = blueprint_content.replace(key, response, 1)

print(blueprint_content)

generated_text = open('generated.txt', 'w')

generated_text.write(blueprint_content)

generated_text.close()

blueprint_file.close()
