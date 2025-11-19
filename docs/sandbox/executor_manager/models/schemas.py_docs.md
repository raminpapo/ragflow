# File Documentation: schemas.py

## File Metadata
- **Path**: `sandbox/executor_manager/models/schemas.py`
- **Type**: Python Source Code
- **Size**: 1,871 bytes (1.83 KB)
- **Lines**: 54
- **Words**: 210
- **Characters**: 1,871
- **Last Modified**: 2025-11-19T02:13:23.946579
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
import base64
from typing import Optional

from pydantic import BaseModel, Field, field_validator

from models.enums import ResourceLimitType, ResultStatus, RuntimeErrorType, SupportLanguage, UnauthorizedAccessType


class CodeExecutionResult(BaseModel):
    status: ResultStatus
    stdout: str
    stderr: str
    exit_code: int
    detail: Optional[str] = None

    # Resource usage
    time_used_ms: Optional[float] = None
    memory_used_kb: Optional[float] = None

    # Error details
    resource_limit_type: Optional[ResourceLimitType] = None
    unauthorized_access_type: Optional[UnauthorizedAccessType] = None
    runtime_error_type: Optional[RuntimeErrorType] = None


class CodeExecutionRequest(BaseModel):
    code_b64: str = Field(..., description="Base64 encoded code string")
    language: SupportLanguage = Field(default=SupportLanguage.PYTHON, description="Programming language")
    arguments: Optional[dict] = Field(default={}, description="Arguments")

    @field_validator("code_b64")
    @classmethod
    def validate_base64(cls, v: str) -> str:
        try:
            base64.b64decode(v, validate=True)
            return v
        except Exception as e:
            raise ValueError(f"Invalid base64 encoding: {str(e)}")

```

## High-Level Overview

This is a Python Source Code located at `sandbox/executor_manager/models/schemas.py`.

Contains 2 class(es) and 1 function(s)/method(s).

## Structure Analysis

**Classes** (2): CodeExecutionResult, CodeExecutionRequest
**Top-level Functions** (1): validate_base64

## Detailed Component Breakdown

### Class: `CodeExecutionResult`

### Class: `CodeExecutionRequest`

Methods (1): validate_base64


## Dependencies & Imports

- `base64`
- `models.enums`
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

- Potential test files: `sandbox/executor_manager/models/schemas_test.py`, `sandbox/executor_manager/models/schemas.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [schemas.py_kw.md](./schemas.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.933110*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
