import re


def is_hex_color(text):
    return re.fullmatch(r"#[0-9a-fA-F]{6}", text) is not None


text = input("Enter a hex color: ")
print(is_hex_color(text))
