def sort_words_in_sentence(sentence):
    words = sentence.split()
    words.sort()
    return ' '.join(words)

# Example usage:
input_sentence = "machine learning is fun"
output_sentence = sort_words_in_sentence(input_sentence)
print(output_sentence)
