class Note:
    """Жазбаны сипаттайтын класс."""
    def __init__(self, title, text, tags):
        if not title:
            raise ValueError("title бос болмауы керек")
        self._title = title
        self._text = text
        self._tags = tags

    def __str__(self):
        return f"{self._title}: {self._text} {self._tags}"

    def word_count(self):
        return len(self._text.split())
