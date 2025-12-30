import Comment

class Discussion:
    def __init__(self, url, title, author, date, content, comments=[]):
        self.url = url
        self.title = title
        self.author = author
        self.date = date
        self.content = content
        self.comments = comments

    def to_dict(self):
        return {
            'url': self.url,
            'title': self.title,
            'author': self.author,
            'date': self.date,
            'content': self.content,
            'comments': [comment.to_dict() for comment in self.comments]
        }

    @classmethod
    def from_dict(cls, data):
        url = data['url']
        title = data['title']       
        author = data['author']
        comments_dict = data['comments']
        content = data['content']
        comments = [Comment.from_dict(comment) for comment in comments_dict]

        return cls(
            url=url,
            title=title,
            author=author,
            comments=comments
        )

    def __eq__(self, other):
        if not isinstance(other, Discussion): return False
        return (self.url == other.url and
                self.author == other.author and
                self.date == other.date and
                self.content == other.content and
                self.comments == other.comments)