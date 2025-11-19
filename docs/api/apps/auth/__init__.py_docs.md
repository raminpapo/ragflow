# File Documentation: __init__.py

## File Metadata
- **Path**: `api/apps/auth/__init__.py`
- **Type**: Python Source Code
- **Size**: 1,238 bytes (1.21 KB)
- **Lines**: 41
- **Words**: 150
- **Characters**: 1,238
- **Last Modified**: 2025-11-19T02:13:23.716576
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

from .oauth import OAuthClient
from .oidc import OIDCClient
from .github import GithubOAuthClient


CLIENT_TYPES = {
    "oauth2": OAuthClient,
    "oidc": OIDCClient,
    "github": GithubOAuthClient
}


def get_auth_client(config)->OAuthClient:
    channel_type = str(config.get("type", "")).lower()
    if channel_type == "":
        if config.get("issuer"):
            channel_type = "oidc"
        else:
            channel_type = "oauth2"
    client_class = CLIENT_TYPES.get(channel_type)
    if not client_class:
        raise ValueError(f"Unsupported type: {channel_type}")

    return client_class(config)

```

## High-Level Overview

This is a Python Source Code located at `api/apps/auth/__init__.py`.

## Structure Analysis

**Top-level Functions** (1): get_auth_client

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `GithubOAuthClient`
- `OAuthClient`
- `OIDCClient`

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

- Potential test files: `api/apps/auth/__init___test.py`, `api/apps/auth/__init__.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [__init__.py_kw.md](./__init__.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.427930*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
