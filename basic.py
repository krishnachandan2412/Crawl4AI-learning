
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():

    async with AsyncWebCrawler() as crawler:

        result = await crawler.arun(
            url="https://example.com"
        )

        if result.success:

            print("SUCCESS: Website crawled!")

            print("\nExtracted Markdown:")
            print(result.markdown[:1000])

            with open(
                "output.md",
                "w",
                encoding="utf-8"
            ) as file:
                file.write(result.markdown)

            print("\nMarkdown saved to output.md")

        else:
            print("Crawling failed:")
            print(result.error_message)


if __name__ == "__main__":
    asyncio.run(main())
