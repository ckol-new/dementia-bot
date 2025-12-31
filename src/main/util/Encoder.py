import json
from model.Discussion import Discussion
from model.Author import Author
from model.Comment import Comment
from sentence_transformers import SentenceTransformer
from model.EmbeddedComment import EmbeddedComment
from model.EmbeddedDiscussion import EmbeddedDiscussion

# encode sentence
def break_into_sentence(content, delimiter='\n'):
    if not content: return None
    if len(content) == 0: return None

    sentences = content.split(delimiter)
    return sentences

# def encode sentence
def encode_sentence(model, sentence):
    return model.encode(sentence)

# encodes array of dictionaries of comments
def encode_comments(model, comments_dict):
    embedded_comments = []
    for comment_dict in comments_dict:
        #encode content
        url = comment_dict['url']
        author_dict = comment_dict['author']
        author = Author.from_dict(author_dict)
        date = comment_dict['date']
        content = comment_dict['content']

        # break content into sentences
        sentences = break_into_sentence(content)
        if not sentences: break

        # vectorize each sentence
        embedded_content = []
        for sentence in sentences:
            embedded_sentence = encode_sentence(model, sentence)
            embedded_content.append(embedded_sentence)

        # get embedded comments object
        if not author:
            
        e_comment = EmbeddedComment(url=url, author=author, date=date, content=embedded_content)
        embedded_comments.append(e_comment)
    
    return embedded_comments

# def encode block of texgt
# return array of np array
def encode_discussion(model, discussion_dict):
    # get url
    url = discussion_dict['url']

    # get date
    date = discussion_dict['date']

    # get id
    id = discussion_dict['id']

    # get author
    author = Author.from_dict(discussion_dict['author'])

    # encode title
    title = discussion_dict['title']
    e_title = encode_sentence(model, title)

    # encode content
    content = discussion_dict['content']
    sentences = break_into_sentence(content)
    if not sentences: return None

    e_content = []
    for sentence in sentences:
        e_sentence = encode_sentence(model, sentence)
        e_content.append(e_sentence)
    
    # encode comments
    comments_dict = discussion_dict['comments']
    e_comments = encode_comments(model, comments_dict)

    # get embedded discussion object
    e_discussion = EmbeddedDiscussion(url, id, e_title, author, date, e_content, e_comments)

    return e_discussion

def save_encoded_discussion(file, embedded_discussion):
    if not embedded_discussion: return None
    file.write(json.dumps(embedded_discussion.to_dict()))
    file.write('\n')

# encode entire jsonl
def encode(input_path, output_path, limit=None):
    model = SentenceTransformer('all-MiniLM-L6-v2')

    with open(input_path, 'r') as rf:
        with open(output_path, 'w') as wf:
            num = 0
            for line in rf:
                if limit:
                    if num >= limit: break
                if num % 10 == 0: print(num)               

                num += 1

                # get embedded discussion
                if line == "\n" or line is None:
                    continue
                e_discussion = encode_discussion(model, json.loads(line))

                # write embedded discussion
                save_encoded_discussion(wf, e_discussion)
                
    

