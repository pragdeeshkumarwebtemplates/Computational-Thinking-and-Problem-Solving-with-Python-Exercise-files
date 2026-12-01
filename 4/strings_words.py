sentence = input("Enter a sentence: ")
words = sentence.split()

if words:
    longest_word = max(words, key=len)
    print("Number of words:", len(words))
    print("Longest word:", longest_word)
else:
    print("Number of words: 0")
    print("Longest word: None")
