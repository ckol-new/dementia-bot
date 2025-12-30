from model.ALZConnectedCrawler import ALZConnectedCrawler
import sys

def main():
    seedpath = r'C:\Users\wslam\Everything\health_city_lab\dementia-bot-v2\src\data\crawler_output\ADZConnected\early_onset_seed.json'
    crawl_output_path = r'C:\Users\wslam\Everything\health_city_lab\dementia-bot-v2\src\data\crawler_output\ADZConnected\early_onset_output.json'
    crawler = ALZConnectedCrawler(seed_path=seedpath, crawl_output_path=crawl_output_path)

    url_base = 'https://alzconnected.org/categories/i-have-younger-onset-alzheimers'
    num = 10
    crawler.main_crawl(url_base, num)


if __name__ == "__main__":
    main()
