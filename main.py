class TextAnalyzer:
    def __init__(self, text):
        self.text = text
        self.letters = 0
        self.numbers = 0
        self.special_chars = 0

    def analyze(self):
        for char in self.text:
            if char.isalpha():
                self.letters += 1
            elif char.isdigit():
                self.numbers += 1
            elif not char.isspace():
                self.special_chars += 1

    def get_results(self):
        return self.letters, self.numbers, self.special_chars

def main():
    text = input("Enter a text: ")
    analyzer = TextAnalyzer(text)
    analyzer.analyze()
    letters, numbers, special_chars = analyzer.get_results()
    print(f"Letters: {letters}")
    print(f"Numbers: {numbers}")
    print(f"Special characters: {special_chars}")

def test_analyzer():
    analyzer = TextAnalyzer("Hello123!@#")
    analyzer.analyze()
    letters, numbers, special_chars = analyzer.get_results()
    assert letters == 5
    assert numbers == 3
    assert special_chars == 3

def test_empty_text():
    analyzer = TextAnalyzer("")
    analyzer.analyze()
    letters, numbers, special_chars = analyzer.get_results()
    assert letters == 0
    assert numbers == 0
    assert special_chars == 0

def test_text_with_spaces():
    analyzer = TextAnalyzer("Hello World 123")
    analyzer.analyze()
    letters, numbers, special_chars = analyzer.get_results()
    assert letters == 10
    assert numbers == 3
    assert special_chars == 0

def test_text_with_special_chars():
    analyzer = TextAnalyzer("Hello!@#World")
    analyzer.analyze()
    letters, numbers, special_chars = analyzer.get_results()
    assert letters == 10
    assert numbers == 0
    assert special_chars == 3

if __name__ == "__main__":
    main()
    test_analyzer()
    test_empty_text()
    test_text_with_spaces()
    test_text_with_special_chars()