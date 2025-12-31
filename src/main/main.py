from util.Encoder import encode
from model.ALZConnectedCrawler import ALZConnectedCrawler
from util.ALZConnectedScraper import ALZScraper
import sys

def test():
    seedpath = r'C:\Users\wslam\Everything\health_city_lab\dementia-bot-v2\src\data\crawler_output\ADZConnected\test_seed.json'
    crawl_output_path = r'C:\Users\wslam\Everything\health_city_lab\dementia-bot-v2\src\data\crawler_output\ADZConnected\test_output.json'
    crawler = ALZConnectedCrawler(seed_path=seedpath, crawl_output_path=crawl_output_path)

    url_base = 'https://alzconnected.org/categories/i-have-younger-onset-alzheimers'
    num = 1
    crawler.main_crawl(url_base, num)

def test2():
    input_path= r'C:\Users\wslam\Everything\health_city_lab\dementia-bot-v2\src\data\crawler_output\ADZConnected\crawler_output_caregiver_general_p1-100.jsonl'
    output_path = r'C:\Users\wslam\Everything\health_city_lab\dementia-bot-v2\src\data\scraper_output\ADZConnected\scraped_caregiver_general_p1-100.jsonl'

    ALZScraper.scrape(input_path, output_path)

def main():
    test2()







if __name__ == "__main__":
    main()
