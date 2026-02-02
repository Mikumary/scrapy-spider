#these files defines which website to scrape or extract data 

from pathlib import Path #path helps me to work files amd folder easily 

import scrapy

#creating spider it inherits from scrapy.spider
class QuotesSpider(scrapy.Spider):
    name = "quotes" #these is the spider name used to run the spider it must be unique

    async def start(self):
        urls = [
            "https://quotes.toscrape.com/page/1/",
            "https://quotes.toscrape.com/page/2/",
        ]
        for url in urls:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        page = response.url.split("/")[-2]
        filename = f"quotes-{page}.html"
        Path(filename).write_bytes(response.body)
        self.log(f"Saved file {filename}")