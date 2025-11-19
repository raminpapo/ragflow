# File Documentation: crawler.py

## File Metadata
- **Path**: `agent/tools/crawler.py`
- **Type**: Python Source Code
- **Size**: 2,461 bytes (2.40 KB)
- **Lines**: 75
- **Words**: 283
- **Characters**: 2,461
- **Last Modified**: 2025-11-19T02:13:23.710576
- **Extension**: `.py`

## Original Source

```python
#
#  Copyright 2024 The InfiniFlow Authors. All Rights Reserved.
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.
#
from abc import ABC
import asyncio
from crawl4ai import AsyncWebCrawler
from agent.tools.base import ToolParamBase, ToolBase



class CrawlerParam(ToolParamBase):
    """
    Define the Crawler component parameters.
    """

    def __init__(self):
        super().__init__()
        self.proxy = None
        self.extract_type = "markdown"

    def check(self):
        self.check_valid_value(self.extract_type, "Type of content from the crawler", ['html', 'markdown', 'content'])


class Crawler(ToolBase, ABC):
    component_name = "Crawler"

    def _run(self, history, **kwargs):
        from api.utils.web_utils import is_valid_url
        ans = self.get_input()
        ans = " - ".join(ans["content"]) if "content" in ans else ""
        if not is_valid_url(ans):
            return Crawler.be_output("URL not valid")
        try:
            result = asyncio.run(self.get_web(ans))

            return Crawler.be_output(result)

        except Exception as e:
            return Crawler.be_output(f"An unexpected error occurred: {str(e)}")

    async def get_web(self, url):
        if self.check_if_canceled("Crawler async operation"):
            return

        proxy = self._param.proxy if self._param.proxy else None
        async with AsyncWebCrawler(verbose=True, proxy=proxy) as crawler:
            result = await crawler.arun(
                url=url,
                bypass_cache=True
            )

            if self.check_if_canceled("Crawler async operation"):
                return

            if self._param.extract_type == 'html':
                return result.cleaned_html
            elif self._param.extract_type == 'markdown':
                return result.markdown
            elif self._param.extract_type == 'content':
                return result.extracted_content
            return result.markdown

```

## High-Level Overview

This is a Python Source Code located at `agent/tools/crawler.py`.

Contains 2 class(es) and 3 function(s)/method(s).

## Structure Analysis

**Classes** (2): CrawlerParam, Crawler
**Top-level Functions** (3): __init__, check, _run

## Detailed Component Breakdown

### Class: `CrawlerParam`

Methods (2): __init__, check

### Class: `Crawler`

Methods (2): _run, get_web


## Dependencies & Imports

- `abc`
- `agent.tools.base`
- `api.utils.web_utils`
- `asyncio`
- `crawl4ai`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

No specific performance or security concerns detected in automated analysis.

## Related Files

- Potential test files: `agent/tools/crawler_test.py`, `agent/tools/crawler.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [crawler.py_kw.md](./crawler.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.366597*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
