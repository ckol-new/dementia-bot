import numpy as np
from Author import Author

class EmbeddedComment:
    def __init__(self, url, author, date, content):
        self.url = url
        self.author = author
        self.date = date
        self.content = content # np array

    def to_dict(self):
        return {
            'url': self.url,
            'author': self.author.to_dict(),
            'date': self.date,
            'content': {
                '__np_array': True,
                'dtype': str(self.content.dtype),
                'vector': self.content.tolist()
            }
        }

    @classmethod
    def from_dict(cls, data):
        url = data['url']
        author = Author.from_dict(data['author'])
        date = data['date']
        content_dict = data['content']
        dtype = np.dtype(content_dict['dtype'])
        npvector = np.array(content_dict['vector'], dtype=dtype)

        return cls(
            url=url,
            author=author,
            date=date,
            content=npvector
        )

    def __eq__(self, other):
        if not isinstance(other, EmbeddedComment): return False
        return (self.url == other.url and
                self.author == other.author and
                self.date == other.date and
                np.array_equal(self.content, other.content))