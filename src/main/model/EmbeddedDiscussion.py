import numpy as np
from EmbeddedComment import EmbeddedComment
from Author import Author

class EmbeddedDiscussion:
    def __init__(self, url, id, title, author, date, content, comments=[]):
        self.url = url
        self.id = id
        self.title = title
        self.author = author
        self.date = date
        self.content = content
        self.comments = comments

    def to_dict(self):
        return {
            'url': self.url,
            'id': self.id,
            'title': {
                '__nd_array': True,
                'dtype': str(self.title.dtype),
                'vector': self.title.tolist()
            },
            'author': self.author.to_dict(),
            'date': self.date,
            'content': 
                [
                    {
                    '__nd_array': True,
                    'dtype': str(self.sentence.dtype),
                    'vector': self.sentence.tolist()
                    } for sentence in self.content
                ],
            'comments': [comment.to_dict() for comment in self.comments]
        }

    @classmethod
    def from_dict(cls, data):
        url = data['url']       
        id = data['id']
        author = Author.from_dict(data['author'])

        title_dict = data['title']
        title_dtype = np.dtype(title_dict['dtype'])
        title_vector = np.array(title_dict['vector'], dtype=title_dtype)

        date = data['date']

        content_dict = data['content']
        content_arr = list(content_dict)

        # deserialize list of np.vectors
        content = []
        for sentence_dict in content_arr:
            dtype = np.dtype(sentence_dict['dtype'])
            vector_dict = sentence_dict['vector']
            vector_list = list(vector_dict)
            npvector = np.array(vector_list, dtype=dtype)
            content.append(npvector)
        
        # deserialize comments
        comments_dict = data['comments']
        comments_list = list(comments_dict)
        comments = [EmbeddedComment.from_dict(comment) for comment in comments_list]

        return cls(
            url=url,
            id=id,
            title=title_vector,
            author=author,
            content=content,
            comments=comments
        )
    
    def __eq__(self, other):
        if not isinstance(other, EmbeddedDiscussion): return None

        return (
            self.url == other.url and
            self.id == other.id and
            np.array_equal(self.title, other.title) and
            self.author == other.author and
            self.content == other.content and
            self.comments == other.comments
        )



        
