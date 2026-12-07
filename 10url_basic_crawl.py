
import asyncio
import csv

from crawl4ai import AsyncWebCrawler


urls = [
    "https://en.wikipedia.org/wiki/Artificial_intelligence",
    "https://en.wikipedia.org/wiki/Machine_learning",
    "https://en.wikipedia.org/wiki/Deep_learning",
    "https://en.wikipedia.org/wiki/Computer_science",
    "https://en.wikipedia.org/wiki/Data_science",
    "https://en.wikipedia.org/wiki/Computer_programming",
    "https://en.wikipedia.org/wiki/Python_(programming_language)",
    "https://en.wikipedia.org/wiki/Internet",
    "https://en.wikipedia.org/wiki/World_Wide_Web",
    "https://en.wikipedia.org/wiki/Robotics"
]


async def main():

    async with AsyncWebCrawler() as crawler:

        results = await crawler.arun_many(urls=urls)

        print("Total URLs:", len(urls))
        print("Results received:", len(results))

        with open(
            "wikipedia_results_basic.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)
            writer.writerow(["URL", "Success", "Title"])

            for result in results:

                print("URL:", result.url)
                print("Success:", result.success)

                writer.writerow([
                    result.url,
                    result.success,
                    result.metadata.get("title", "")
                ])

    print("Results saved to wikipedia_results_basic.csv")


if __name__ == "__main__":
    asyncio.run(main())
