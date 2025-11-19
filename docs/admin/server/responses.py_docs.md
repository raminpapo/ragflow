# File Documentation: responses.py

## File Metadata
- **Path**: `admin/server/responses.py`
- **Type**: Python Source Code
- **Size**: 977 bytes (0.95 KB)
- **Lines**: 33
- **Words**: 132
- **Characters**: 977
- **Last Modified**: 2025-11-19T02:13:23.661575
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
from flask import jsonify


def success_response(data=None, message="Success", code=0):
    return jsonify({
        "code": code,
        "message": message,
        "data": data
    }), 200


def error_response(message="Error", code=-1, data=None):
    return jsonify({
        "code": code,
        "message": message,
        "data": data
    }), 400

```

## High-Level Overview

This is a Python Source Code located at `admin/server/responses.py`.

## Structure Analysis

**Top-level Functions** (2): success_response, error_response

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `flask`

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

- Potential test files: `admin/server/responses_test.py`, `admin/server/responses.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [responses.py_kw.md](./responses.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.117804*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
