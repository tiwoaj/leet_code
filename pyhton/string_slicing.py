def remove_chars(word, num):
    print('Original string: ', word)
    res = word[num:]
    return res
print('Removing character from string')
print(remove_chars("pynative", 4))
print(remove_chars("pynative", 2))
