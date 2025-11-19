# File Documentation: __init__.py

## File Metadata
- **Path**: `sdk/python/ragflow_sdk/__init__.py`
- **Type**: Python Source Code
- **Size**: 1,131 bytes (1.10 KB)
- **Lines**: 40
- **Words**: 150
- **Characters**: 1,131
- **Last Modified**: 2025-11-19T02:13:23.954579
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

from beartype.claw import beartype_this_package
beartype_this_package()

import importlib.metadata

from .ragflow import RAGFlow
from .modules.dataset import DataSet
from .modules.chat import Chat
from .modules.session import Session
from .modules.document import Document
from .modules.chunk import Chunk
from .modules.agent import Agent

__version__ = importlib.metadata.version("ragflow_sdk")

__all__ = [
    "RAGFlow",
    "DataSet",
    "Chat",
    "Session",
    "Document",
    "Chunk",
    "Agent"
]
```

## High-Level Overview

This is a Python Source Code located at `sdk/python/ragflow_sdk/__init__.py`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `Agent`
- `Chat`
- `Chunk`
- `DataSet`
- `Document`
- `RAGFlow`
- `Session`
- `beartype.claw`
- `importlib.metadata`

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

- Potential test files: `sdk/python/ragflow_sdk/__init___test.py`, `sdk/python/ragflow_sdk/__init__.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [__init__.py_kw.md](./__init__.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.990347*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
