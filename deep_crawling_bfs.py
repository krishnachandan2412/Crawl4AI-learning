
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

    # Step 1: Set URL filters
    filters = FilterChain([
        DomainFilter(
            allowed_domains=["en.wikipedia.org"]
        ),
        URLPatternFilter(
            patterns=["https://en.wikipedia.org/wiki/*"]
        )
    ])

    # Step 2: Configure BFS
    strategy = BFSDeepCrawlStrategy(
        max_depth=2,
        max_pages=10,
        include_external=False,
        filter_chain=filters
    )

    # Step 3: Configure crawler
    config = CrawlerRunConfig(
        deep_crawl_strategy=strategy,
        verbose=True
    )

    # Step 4: Start crawling
    async with AsyncWebCrawler() as crawler:

        results = await crawler.arun(
            url="https://en.wikipedia.org/wiki/Python_(programming_language)",
            config=config
        )

        print("Total pages:", len(results))

        # Step 5: Save results to CSV
        with open(
            "bfs_results.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Title",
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

                print(
                    "Title:", title,
                    "| Depth:", depth,
                    "| URL:", result.url
                )

        print("\nBFS CSV saved successfully!")


if __name__ == "__main__":
    asyncio.run(main())
