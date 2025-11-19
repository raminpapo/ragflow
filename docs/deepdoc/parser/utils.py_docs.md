# File Documentation: utils.py

## File Metadata
- **Path**: `deepdoc/parser/utils.py`
- **Type**: Python Source Code
- **Size**: 1,023 bytes (1.00 KB)
- **Lines**: 33
- **Words**: 138
- **Characters**: 1,023
- **Last Modified**: 2025-11-19T02:13:23.774577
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

from rag.nlp import find_codec


def get_text(fnm: str, binary=None) -> str:
    txt = ""
    if binary:
        encoding = find_codec(binary)
        txt = binary.decode(encoding, errors="ignore")
    else:
        with open(fnm, "r") as f:
            while True:
                line = f.readline()
                if not line:
                    break
                txt += line
    return txt

```

## High-Level Overview

This is a Python Source Code located at `deepdoc/parser/utils.py`.

## Structure Analysis

**Top-level Functions** (1): get_text

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `rag.nlp`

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

- Potential test files: `deepdoc/parser/utils_test.py`, `deepdoc/parser/utils.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [utils.py_kw.md](./utils.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.121439*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
