import re


def is_course_code(text):
    return re.fullmatch(r"[A-Z]{3}\d{3}", text) is not None


text = input("Enter a course code: ")
print(is_course_code(text))
