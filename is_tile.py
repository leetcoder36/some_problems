def is_title(input: str):
    words = input.split(" ")
    for word in words:
        if not word[0].isupper():
            return False
        
    return True


print(is_title("The Lord Of the Rings"))
