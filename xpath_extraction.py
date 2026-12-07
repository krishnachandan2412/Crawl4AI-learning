
import asyncio
import json

from crawl4ai import (
    AsyncWebCrawler,
    CrawlerRunConfig,
    JsonXPathExtractionStrategy
)

html = """
<html>
<body>
    <div class="product">
        <h2>Python Course</h2>
        <span class="price">999</span>
    </div>

    <div class="product">
        <h2>AI Course</h2>
        <span class="price">1499</span>
    </div>
</body>
</html>
"""

async def main():

    schema = {
    "name": "Product Information",
    "baseSelector": "//div[@class='product']",
    "fields": [
        {
            "name": "title",
            "selector": ".//h2",
            "type": "text"
        },
        {
            "name": "price",
            "selector": ".//span[@class='price']",
            "type": "text"
        }
    ]
}

    strategy = JsonXPathExtractionStrategy(schema, verbose=True)

    config = CrawlerRunConfig(
        extraction_strategy=strategy
    )

    async with AsyncWebCrawler() as crawler:

        result = await crawler.arun(
            url="raw://" + html,
            config=config
        )

        if result.success and result.extracted_content:

            data = json.loads(result.extracted_content)

            print(json.dumps(
                data,
                indent=4
            ))
            with open("xpath_output.md", "w", encoding="utf-8") as file:
                file.write("# XPath Extraction Results\n\n")
                file.write("```json\n")
                file.write(json.dumps(data, indent=4))
                file.write("\n```\n")

            print("XPath extraction successful!")
            print(data)

        else:
            print("Extraction failed:", result.error_message)


if __name__ == "__main__":
    asyncio.run(main())
