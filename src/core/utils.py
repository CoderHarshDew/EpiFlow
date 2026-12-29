

def to_camel_case(s):
    words = s.split(" ")
    t = ""
    for i, word in enumerate(words):
        if i == 0:
            t += word.lower()
        else:
            t += word.title()
    return t

def to_snake_case(s):
    words = s.split(" ")
    words = [word.lower() for word in words]
    return "_".join(words)