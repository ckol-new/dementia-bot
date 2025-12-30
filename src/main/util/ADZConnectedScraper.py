import json
import requests
from bs4 import BeautifulSoup

# util library 
def request_page(url, header=None):
    # get header if not defined
    if not header:
        header = {
            'User-Agent': 'CCBot/2.0 (https://commoncrawl.org/faq/)',
        }

    try:
        # request page
        response = requests.get(url, headers=header)
        if response.status_code == 200:
            pass
        else: print(f"REQUEST FAILED FOR {url} - status code: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(e)
        
    # return response text
    return response.text

def crawl_page(html_text, limit=None):
    soup = BeautifulSoup(html_text, 'html.parser')
    crawl_result = set()

    num_visited = 0
    for link in soup.find_all('a'):
        if limit:
            if num_visited >= limit:
                return crawl_result
        num_visited += 1 

        if num_visited % 10 == 0:
            print(num_visited)

        link_text = link.get('href')

        if not '/discussion/' in link_text:
            continue
        
        crawl_result.add(link_text)
    
    return crawl_result

# util class (no instance)
class ADZScraper:
    @classmethod
    def __get_title(cls, soup):
        return soup.title.string

    @classmethod
    def __get_discussion_id(cls, soup):
        ...

    @classmethod
    def __get_discussion_author(cls, soup):
        ...

    @classmethod
    def __get_discussion_content(cls, soup):
        ...
    
    @classmethod
    def __get_discussion_date(cls, soup):
        ...

    
    @classmethod
    def __get_comment_author(cls, soup):
        ...


    @classmethod
    def __get_comment_date(cls, soup):
        ...

    @classmethod
    def __get_comment_content(cls, soup):
        ...

    @classmethod
    def get_discussion_post(cls, url):
        # get page

        # get soup obj       

        # get title

        # get author

        # get date

        # get content

        # for each comment
            # get comment author

            # get comment date

            # get comment content
        ...
        