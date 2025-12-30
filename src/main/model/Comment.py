class Comment:
    def __init__(self, url, author, date, content):
        self.url = url
        self.author = author
        self.date = date
        self.content = content

    def to_dict(self):
        return {
            'url': self.url,
            'author': self.author,
            'date': self.date,
            'content': self.content
        }

    @classmethod
    def from_dict(cls, data):
        url = data['url']
        author = data['author ']
        date = data['date']
        content = data['content']

        return cls(
            url=url,
            author=author,
            date=date,
            content=content
        )

    def __eq__(self, other):
        if not isinstance(other, Comment): return False
        return (self.url == other.url and
                self.author == other.author and
                self.date == other.date and
                self.content == other.content)