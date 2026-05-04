class Reverse:
    def __init__(self, s=""):
        """
        Constructor with a default value for string s.
        """
        self.s = s

    def get_reversed(self):
        """
        Method that returns the reversed string.
        """
        return self.s[::-1]

user_word = input("Enter a word to reverse: ")

reverser = Reverse(user_word)

result = reverser.get_reversed()
print(f"Reversed string: {result}")