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

def main():
    input_path= r'C:\Users\wslam\Everything\health_city_lab\dementia-bot-v2\src\data\crawler_output\ADZConnected\early_onset_output.json'
    output_path = r'C:\Users\wslam\Everything\health_city_lab\dementia-bot-v2\src\data\scraper_output\ADZConnected\scraped_early_onset_output.jsonl'

    ALZScraper.scrape(input_path, output_path)
    




if __name__ == "__main__":
    main()
