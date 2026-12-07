
import asyncio
import json

from crawl4ai import (
    AsyncWebCrawler,
    CrawlerRunConfig,
    JsonCssExtractionStrategy
)

# Sample website HTML
html = """
<html>
<body>
    <div class="product">
        <h2>Python Course</h2>
        <span class="price">999</span>
        <a href="https://example.com/python">View Course</a>
    </div>

    <div class="product">
        <h2>AI Course</h2>
        <span class="price">1499</span>
        <a href="https://example.com/ai">View Course</a>
    </div>
</body>
</html>
"""

async def main():

    # 1. Define what information we want
    schema = {
        "name": "Product Information",
        "baseSelector": ".product",
        "fields": [
            {
                "name": "title",
                "selector": "h2",
                "type": "text"
            },
            {
                "name": "price",
                "selector": ".price",
                "type": "text"
            },
            {
                "name": "link",
                "selector": "a",
                "type": "attribute",
                "attribute": "href"
            }
        ]
    }

    # 2. Create extraction strategy
    strategy = JsonCssExtractionStrategy(schema)

    # 3. Configure crawler
    config = CrawlerRunConfig(
        extraction_strategy=strategy
    )

    # 4. Run crawler
    async with AsyncWebCrawler() as crawler:

        result = await crawler.arun(
            url="raw://" + html,
            config=config
        )

        if result.success and result.extracted_content:

            data = json.loads(result.extracted_content)

            print(json.dumps(
                data,
                indent=4,
                ensure_ascii=False
            ))
            with open("css_output.md", "w", encoding="utf-8") as file:
                file.write("# CSS Extraction Results\n\n")
                file.write("```json\n")
                file.write(json.dumps(data, indent=4))
                file.write("\n```\n")

            print("CSS extraction successful!")
            print(data)

        else:
            print("Extraction failed:", result.error_message)


if __name__ == "__main__":
    asyncio.run(main())
