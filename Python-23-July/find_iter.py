import re

sentence = "The rain in Spain is mainly in the plain"
transport_code = "TN 40 AP 39 TS 01 KA 19"

match_sentence = re.finditer(r"\bin\b", sentence)
print("Matches in sentence")
for match in match_sentence:
    print(match.group(), "===> starts at : ", match.start(), "===> ends at : ", match.end())

match_transport_code = re.finditer(r"[A-Za-z]+", transport_code)
print("\nMatches in transport code")
for match in match_transport_code:
    print(match.group(), "===> starts at : ", match.start(), "===> ends at : ", match.end())