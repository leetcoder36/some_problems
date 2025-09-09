
def countVowels(input:str):
    vowels = set(['a', 'e', 'i', 'o', 'u'])
    count = 0
    for char in input:
        if char.lower() in vowels:
            count += 1

    return count

print(countVowels("banana"))
