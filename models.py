class Note:
    def __init__(self, title, text, tags):
        self._title = title
        self._text = text
        self._tags = tags

    def __str__(self):
        return f"{self._title}: {self._text} {self._tags}"
