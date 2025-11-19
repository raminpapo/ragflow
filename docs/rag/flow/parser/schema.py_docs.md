# File Documentation: schema.py

## File Metadata
- **Path**: `rag/flow/parser/schema.py`
- **Type**: Python Source Code
- **Size**: 989 bytes (0.97 KB)
- **Lines**: 25
- **Words**: 133
- **Characters**: 989
- **Last Modified**: 2025-11-19T02:13:23.838577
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
from pydantic import BaseModel, ConfigDict, Field


class ParserFromUpstream(BaseModel):
    created_time: float | None = Field(default=None, alias="_created_time")
    elapsed_time: float | None = Field(default=None, alias="_elapsed_time")

    name: str
    file: dict | None = Field(default=None)
    model_config = ConfigDict(populate_by_name=True, extra="forbid")

```

## High-Level Overview

This is a Python Source Code located at `rag/flow/parser/schema.py`.

Contains 1 class(es) and 0 function(s)/method(s).

## Structure Analysis

**Classes** (1): ParserFromUpstream

## Detailed Component Breakdown

### Class: `ParserFromUpstream`


## Dependencies & Imports

- `pydantic`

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

- Potential test files: `rag/flow/parser/schema_test.py`, `rag/flow/parser/schema.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [schema.py_kw.md](./schema.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.671443*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
