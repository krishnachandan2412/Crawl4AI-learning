
import asyncio
import json

from crawl4ai import (
    AsyncWebCrawler,
    CrawlerRunConfig,
    RegexExtractionStrategy
)

html = """
<html>
<body>
    <p>Email: test@gmail.com</p>
    <p>Phone: +91 9876543210</p>
    <p>Date: 2026-12-07</p>
    <p>Website: https://example.com</p>
</body>
</html>
"""

async def main():

    patterns = {
        "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",

        "phone": r"\+91[\s-]?[6-9]\d{9}",

        "date": r"\d{4}-\d{2}-\d{2}",

        "url": r"https?://[^\s<>]+"
    }

    strategy = RegexExtractionStrategy(
        custom=patterns,
        input_format="html"
    )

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
            with open("regex_output.md", "w", encoding="utf-8") as file:
                file.write("# Regex Extraction Results\n\n")
                file.write("```json\n")
                file.write(json.dumps(data, indent=4))
                file.write("\n```\n")

            print("Regex extraction successful!")
            print(data)

        else:
            print("Extraction failed:", result.error_message)


if __name__ == "__main__":
    asyncio.run(main())
