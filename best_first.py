
import asyncio
import csv

from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from crawl4ai.deep_crawling import BestFirstCrawlingStrategy
from crawl4ai.deep_crawling.filters import (
    FilterChain,
    DomainFilter,
    URLPatternFilter
)
from crawl4ai.deep_crawling.scorers import KeywordRelevanceScorer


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

    # Step 2: Configure keyword scorer
    scorer = KeywordRelevanceScorer(
        keywords=["programming", "computer", "software"],
        weight=0.7
    )

    # Step 3: Configure Best-First
    strategy = BestFirstCrawlingStrategy(
        max_depth=2,
        max_pages=10,
        include_external=False,
        filter_chain=filters,
        url_scorer=scorer
    )

    # Step 4: Configure crawler
    config = CrawlerRunConfig(
        deep_crawl_strategy=strategy,
        verbose=True
    )

    # Step 5: Start crawling
    async with AsyncWebCrawler() as crawler:

        results = await crawler.arun(
            url="https://en.wikipedia.org/wiki/Python_(programming_language)",
            config=config
        )

        print("Total pages:", len(results))

        # Step 6: Save results to CSV
        with open(
            "best_first_results.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Title",
                "URL",
                "Depth",
                "Score",
                "Success"
            ])

            for result in results:

                title = result.metadata.get("title", "Unknown")
                depth = result.metadata.get("depth", 0)
                score = result.metadata.get("score", "")

                writer.writerow([
                    title,
                    result.url,
                    depth,
                    score,
                    result.success
                ])

                print(
                    "Title:", title,
                    "| Score:", score,
                    "| Depth:", depth,
                    "| URL:", result.url
                )

        print("\nBest-First CSV saved successfully!")


if __name__ == "__main__":
    asyncio.run(main())
