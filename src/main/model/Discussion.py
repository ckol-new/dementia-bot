from .Comment import Comment
from .Author import Author

class Discussion:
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
            'title': self.title,
            'author': self.author.to_dict(),
            'date': self.date,
            'content': self.content,
            'comments': [comment.to_dict() for comment in self.comments]
        }

    @classmethod
    def from_dict(cls, data):
        url = data['url']
        discussion_id = data['id']
        title = data['title']       
        author_dict = data['author']
        author = Author.from_dict(author_dict)
        comments_dict = data['comments']
        content = data['content']
        comments = [Comment.from_dict(comment) for comment in comments_dict]

        return cls(
            url=url,
            id=discussion_id,
            title=title,
            author=author,
            comments=comments
        )

    def __eq__(self, other):
        if not isinstance(other, Discussion): return False
        return (self.url == other.url and
                self.id == other.id and
                self.author == other.author and
                self.date == other.date and
                self.content == other.content and
                self.comments == other.comments)