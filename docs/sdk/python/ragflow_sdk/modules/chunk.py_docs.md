# File Documentation: chunk.py

## File Metadata
- **Path**: `sdk/python/ragflow_sdk/modules/chunk.py`
- **Type**: Python Source Code
- **Size**: 1,978 bytes (1.93 KB)
- **Lines**: 57
- **Words**: 235
- **Characters**: 1,978
- **Last Modified**: 2025-11-19T02:13:23.956579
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

from .base import Base

class ChunkUpdateError(Exception):
    def __init__(self, code=None, message=None, details=None):
        self.code = code
        self.message = message
        self.details = details
        super().__init__(message)

class Chunk(Base):
    def __init__(self, rag, res_dict):
        self.id = ""
        self.content = ""
        self.important_keywords = []
        self.questions = []
        self.create_time = ""
        self.create_timestamp = 0.0
        self.dataset_id = None
        self.document_name = ""
        self.document_id = ""
        self.available = True
        # Additional fields for retrieval results
        self.similarity = 0.0
        self.vector_similarity = 0.0
        self.term_similarity = 0.0
        self.positions = []
        self.doc_type = ""
        for k in list(res_dict.keys()):
            if k not in self.__dict__:
                res_dict.pop(k)
        super().__init__(rag, res_dict)

    def update(self, update_message: dict):
        res = self.put(f"/datasets/{self.dataset_id}/documents/{self.document_id}/chunks/{self.id}", update_message)
        res = res.json()
        if res.get("code") != 0:
            raise ChunkUpdateError(
                code=res.get("code"),
                message=res.get("message"),
                details=res.get("details")
            )
```

## High-Level Overview

This is a Python Source Code located at `sdk/python/ragflow_sdk/modules/chunk.py`.

Contains 2 class(es) and 3 function(s)/method(s).

## Structure Analysis

**Classes** (2): ChunkUpdateError, Chunk
**Top-level Functions** (3): __init__, __init__, update

## Detailed Component Breakdown

### Class: `ChunkUpdateError`

Methods (1): __init__

### Class: `Chunk`

Methods (2): __init__, update


## Dependencies & Imports

- `Base`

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

- Potential test files: `sdk/python/ragflow_sdk/modules/chunk_test.py`, `sdk/python/ragflow_sdk/modules/chunk.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [chunk.py_kw.md](./chunk.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.002051*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
