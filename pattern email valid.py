import re
pattern=r"^[\W.+-]+@[\W]+\.[a-zA-Z]{2,}$"
def is_valid_email(email):
    return bool(re.match (pattern,email))
print(is_valid_email("siri.vidya@college.edu"))
print(is_valid_email("bad-email@@X"))
print(is_valid_email("no-at-symbol.com"))
