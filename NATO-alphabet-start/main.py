import pandas

alphabets_df = pandas.read_csv("nato_phonetic_alphabet.csv")
alphabets_dict = {row.letter: row.code for (index, row) in alphabets_df.iterrows()}

def generate_phonetic():
    user_word = input("Enter a word: ").upper()
    try:
        code_words = [alphabets_dict[letter] for letter in user_word]
    except KeyError:
        print("Sorry, only letters in the alphabet please.")
        generate_phonetic()
    else:
        print(code_words)

generate_phonetic()