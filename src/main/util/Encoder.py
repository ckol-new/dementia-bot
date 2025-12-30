from model.Author import Author
from model.Discussion import Discussion
from model.Comment import Comment
from sentence_transformers import SentenceTransformer

# encode sentence
def break_into_sentence(content, delimiter='\n'):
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

        # vectorize each sentence
        embedded_content = []
        for sentence in sentences:
            embedded_sentence = encode_sentence(model, sentence)
            embedded_content.append(embedded_sentence)
        

        
        


    ...

# def encode block of texgt
# return array of np array
def encode_discussion(model, discussion_dict):
    title = discussion_dict['title']
    content = discussion_dict['content']
    comments_dict = discussion_dict['comments']

