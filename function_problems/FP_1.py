# The vowel counter

sentence = "My name is Hasnain Zainulabdin"

def vowel_counter(stn):
    counter = 0
    for chars in stn:
        if chars in 'aeiou':
            counter +=1
    return counter
print(vowel_counter(sentence))


