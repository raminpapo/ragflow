# File Documentation: tavily_conn.py

## File Metadata
- **Path**: `rag/utils/tavily_conn.py`
- **Type**: Python Source Code
- **Size**: 2,355 bytes (2.30 KB)
- **Lines**: 68
- **Words**: 238
- **Characters**: 2,355
- **Last Modified**: 2025-11-19T02:13:23.917578
- **Extension**: `.py`

## Original Source

```python
#
#  Copyright 2025 The InfiniFlow Authors. All Rights Reserved.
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
import logging
from tavily import TavilyClient
from common.misc_utils import get_uuid
from rag.nlp import rag_tokenizer


class Tavily:
    def __init__(self, api_key: str):
        self.tavily_client = TavilyClient(api_key=api_key)

    def search(self, query):
        try:
            response = self.tavily_client.search(
                query=query,
                search_depth="advanced",
                max_results=6
            )
            return [{"url": res["url"], "title": res["title"], "content": res["content"], "score": res["score"]} for res in response["results"]]
        except Exception as e:
            logging.exception(e)

        return []

    def retrieve_chunks(self, question):
        chunks = []
        aggs = []
        logging.info("[Tavily]Q: " + question)
        for r in self.search(question):
            id = get_uuid()
            chunks.append({
                "chunk_id": id,
                "content_ltks": rag_tokenizer.tokenize(r["content"]),
                "content_with_weight": r["content"],
                "doc_id": id,
                "docnm_kwd": r["title"],
                "kb_id": [],
                "important_kwd": [],
                "image_id": "",
                "similarity": r["score"],
                "vector_similarity": 1.,
                "term_similarity": 0,
                "vector": [],
                "positions": [],
                "url": r["url"]
            })
            aggs.append({
                "doc_name": r["title"],
                "doc_id": id,
                "count": 1,
                "url": r["url"]
            })
            logging.info("[Tavily]R: "+r["content"][:128]+"...")
        return {"chunks": chunks, "doc_aggs": aggs}
```

## High-Level Overview

This is a Python Source Code located at `rag/utils/tavily_conn.py`.

Contains 1 class(es) and 3 function(s)/method(s).

## Structure Analysis

**Classes** (1): Tavily
**Top-level Functions** (3): __init__, search, retrieve_chunks

## Detailed Component Breakdown

### Class: `Tavily`

Methods (3): __init__, search, retrieve_chunks


## Dependencies & Imports

- `common.misc_utils`
- `logging`
- `rag.nlp`
- `tavily`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Potential test files: `rag/utils/tavily_conn_test.py`, `rag/utils/tavily_conn.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [tavily_conn.py_kw.md](./tavily_conn.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.898171*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
