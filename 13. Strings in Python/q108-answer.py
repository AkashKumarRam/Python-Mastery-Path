"""
Capitalize Long Words

Take a sentence as input. Capitalize only the first letter of each
[Word with more] than 3 characters. Keep the rest as is.
"""

sentence = input("Enter your sentence = ")


def capitalize_words(sentence):

    sentence = sentence.split()

    result = []

    for word in sentence:

        if len(word) > 3:
            result.append(word[0].upper() + word[1:])
        else:
            result.append(word)

    return " ".join(result)


answer = capitalize_words(sentence)
print(answer)
