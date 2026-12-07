
import asyncio
import csv

from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from crawl4ai.deep_crawling import BFSDeepCrawlStrategy
from crawl4ai.deep_crawling.filters import (
    FilterChain,
    DomainFilter,
    URLPatternFilter
)


async def main():

    # 1. Allow only English Wikipedia articles
    filters = FilterChain([
        DomainFilter(
            allowed_domains=["en.wikipedia.org"]
        ),
        URLPatternFilter(
            patterns=["https://en.wikipedia.org/wiki/*"]
        )
    ])

    # 2. Configure deep crawling
    strategy = BFSDeepCrawlStrategy(
        max_depth=2,
        max_pages=10,
        include_external=False,
        filter_chain=filters
    )

    # 3. Configure crawler
    config = CrawlerRunConfig(
        deep_crawl_strategy=strategy,
        verbose=True
    )

    # 4. Start crawling
    async with AsyncWebCrawler() as crawler:

        results = await crawler.arun(
            url="https://en.wikipedia.org/wiki/Python_(programming_language)",
            config=config
        )

        print("\nTotal pages crawled:", len(results))

        # 5. Save results into CSV
        with open(
            "wikipedia_results.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Page Title",
                "URL",
                "Depth",
                "Success"
            ])

            for result in results:

                title = result.metadata.get("title", "Unknown")
                depth = result.metadata.get("depth", 0)

                writer.writerow([
                    title,
                    result.url,
                    depth,
                    result.success
                ])

                print("\nTitle:", title)
                print("URL:", result.url)
                print("Depth:", depth)
                print("Success:", result.success)

    print("\nCSV file created successfully!")


if __name__ == "__main__":
    asyncio.run(main())
