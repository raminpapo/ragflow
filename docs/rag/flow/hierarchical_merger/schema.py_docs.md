# File Documentation: schema.py

## File Metadata
- **Path**: `rag/flow/hierarchical_merger/schema.py`
- **Type**: Python Source Code
- **Size**: 1,620 bytes (1.58 KB)
- **Lines**: 38
- **Words**: 207
- **Characters**: 1,620
- **Last Modified**: 2025-11-19T02:13:23.837577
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
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class HierarchicalMergerFromUpstream(BaseModel):
    created_time: float | None = Field(default=None, alias="_created_time")
    elapsed_time: float | None = Field(default=None, alias="_elapsed_time")

    name: str
    file: dict | None = Field(default=None)
    chunks: list[dict[str, Any]] | None = Field(default=None)

    output_format: Literal["json", "markdown", "text", "html", "chunks"] | None = Field(default=None)
    json_result: list[dict[str, Any]] | None = Field(default=None, alias="json")
    markdown_result: str | None = Field(default=None, alias="markdown")
    text_result: str | None = Field(default=None, alias="text")
    html_result: str | None = Field(default=None, alias="html")

    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    # def to_dict(self, *, exclude_none: bool = True) -> dict:
    #     return self.model_dump(by_alias=True, exclude_none=exclude_none)

```

## High-Level Overview

This is a Python Source Code located at `rag/flow/hierarchical_merger/schema.py`.

Contains 1 class(es) and 0 function(s)/method(s).

## Structure Analysis

**Classes** (1): HierarchicalMergerFromUpstream

## Detailed Component Breakdown

### Class: `HierarchicalMergerFromUpstream`

Methods (1): to_dict


## Dependencies & Imports

- `pydantic`
- `typing`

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

- Potential test files: `rag/flow/hierarchical_merger/schema_test.py`, `rag/flow/hierarchical_merger/schema.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [schema.py_kw.md](./schema.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.661508*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
