from util.ALZConnectedScraper import request_page
from util.ALZConnectedScraper import crawl_page

class ALZConnectedCrawler:
    def __init__(self, seed_path, crawl_output_path, seeds=[], crawl_output=set()):
        self.seeds = seeds
        self.seed_path = seed_path
        self.crawl_output = crawl_output
        self.crawl_output_path = crawl_output_path

    # creates seed txt file, of every page of discussion to scrape from
    def create_seed(self, url_base, num_pages, seed_path=None, start=2):
        # set seed path
        if not seed_path:
            seed_path = self.seed_path

        with open(seed_path, 'w') as f:
            # write first page
            f.write(url_base)
            f.write('\n')

            # loop
            for page in range(start, num_pages + 1):
                f.write(url_base + "/p" + str(page))
                f.write('\n')

    # read lines from seed path to seeds
    def read_seeds(self):
        with open(self.seed_path, 'r') as f:
            # read each line and add to seed
            for line in f:
                if line == None or line == '\n':
                    continue
                    
                self.seeds.append(line)

    # crawl through each seed in seeds, and get all links to discussions
    def crawl(self, limit=None):
        # if no output path specified, use self.outptupath

        # add each crawl result to crawl output: ie. each link to discussion
        for seed in self.seeds:
            # get all links to discussion
            seed_page_html = request_page(seed)

            # get all valid links to discussion
            page_output = crawl_page(seed_page_html)

            # set to crawl_output
            for i in page_output:
                self.crawl_output.add(i)

    # save crawl output ot file
    def save_crawl(self, savepath=None):
        if not savepath:
            savepath = self.crawl_output_path 

        with open(savepath, 'w') as f:
            for link in self.crawl_output:
                f.write(link)
                f.write('\n')

    # main crawl function abstracts all crawling
    def main_crawl(self, url_base, num_pages, seed_path=None, out_path=None, start_p=2):
        self.create_seed(url_base, num_pages,start_p)
        self.read_seeds()
        self.crawl()
        self.save_crawl()
    

    