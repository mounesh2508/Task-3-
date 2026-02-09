sentence = input().lower()

alphabets = set('abcdefghijklmnopqrstuvwxyz')
letters_in_sentence = set(ch for ch in sentence if ch.isalpha())

if alphabets.issubset(letters_in_sentence):
    print("Pangram")
else:
    print("Not a Pangram")
