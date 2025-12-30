class Author:
    def __init__(self, userid, username, link_to_profile):
        self.userid = userid
        self.username = username
        self.link_to_profile = link_to_profile

    def to_dict(self):
        return {
            'userid': self.userid,
            'username': self.username,
            'link_to_profile': self.link_to_profile
        }

    @classmethod
    def from_dict(cls, data):
        userid = data['userid']
        username = data['username']
        link_to_profile = data['link_to_profile']

        return cls(
            userid,
            username,
            link_to_profile
        )

    def __eq__(self, other):
        if not isinstance(other, Author): return False
        return (self.userid == other.userid and
                self.username == other.username and
                self.link_to_profile == other.link_to_profile)
