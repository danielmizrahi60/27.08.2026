def count_vowels(text):
    vowels = 'aeiou'
    count = 0
    for c in text:
        if c in vowels:
            count += 1
    return count

print(count_vowels('incognito'))
print(count_vowels('missiiiissippi'))
print(count_vowels('xyz'))