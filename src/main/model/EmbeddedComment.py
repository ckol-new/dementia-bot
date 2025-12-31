import numpy as np
from .Author import Author

# serialize list of np array

class EmbeddedComment:
    def __init__(self, url, author, date, content):
        self.url = url
        self.author = author
        self.date = date
        self.content = content# np array

    def to_dict(self):
        return {
            'url': self.url,
            'author': self.author.to_dict(),
            'date': self.date,
            'content': [
                {
                    '__np_array': True,
                    'dtype': str(sentence.dtype),
                    'vector': sentence.tolist()
                } for sentence in self.content
            ]
            
        }

    @classmethod
    def from_dict(cls, data):
        url = data['url']
        author = Author.from_dict(data['author'])
        date = data['date']
        content_dict = data['content']
        content_arr = list(content_dict)

        content = []
        for sentence_dict in content_arr:
            dtype = np.dtype(sentence_dict['dtype'])
            vector_dict = sentence_dict['vector']
            vector_list = list(vector_dict)
            np_vector = np.array(vector_list, dtype=dtype)
            content.append(np_vector)


        return cls(
            url=url,
            author=author,
            date=date,
            content=content
        )

    def __eq__(self, other):
        if not isinstance(other, EmbeddedComment): return False
        return (self.url == other.url and
                self.author == other.author and
                self.date == other.date and
                np.array_equal(self.content, other.content))