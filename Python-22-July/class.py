import re

text  = "ts30ap40tn34ka"
result = re.split(r'\d+', text)
print(result)