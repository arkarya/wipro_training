import re

String = "Hello Welcome to #healthfy program which will give much #fitness"

hashtag = re.findall(r"\#",String)
print(hashtag)
