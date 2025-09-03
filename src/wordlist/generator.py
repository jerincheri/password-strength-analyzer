class WordlistGenerator:
    def __init__(self):
        self.wordlist = []

    def generate_wordlist(self, inputs):
        base_words = []
        for input_str in inputs:
            base_words.append(input_str)
            base_words.append(input_str.lower())
            base_words.append(input_str.upper())
            base_words.append(input_str.capitalize())
            base_words.append(self.leetspeak(input_str))
        
        for year in range(1900, 2023):
            for word in base_words:
                self.wordlist.append(f"{word}{year}")

    def leetspeak(self, word):
        leet_dict = {
            'a': '4', 'b': '8', 'e': '3', 'g': '9', 'i': '1', 'o': '0', 's': '5', 't': '7'
        }
        return ''.join(leet_dict.get(char, char) for char in word)

    def export_wordlist(self, filename):
        with open(filename, 'w') as file:
            for word in self.wordlist:
                file.write(f"{word}\n")