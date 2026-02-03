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
       for qoutes in response.xpath("//div[@class='quote']"):
          yield{
               "text":qoutes.xpath(".//span[@class='text']/text()").get(),
                "author": qoutes.xpath(".//small[@class='author']/text()").get(),
                "tags":qoutes.xpath(".//a[@class='tag']/text()").getall()

          }
    