def move_capital_letters(input: str):
    res = ""
    capitals = ""
    for char in input:
        if char.isupper():
            capitals += char
        else:
            res += char

    res = capitals + res
    return res


print(move_capital_letters("toYOTa"))

        
