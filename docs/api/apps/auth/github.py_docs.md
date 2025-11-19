# File Documentation: github.py

## File Metadata
- **Path**: `api/apps/auth/github.py`
- **Type**: Python Source Code
- **Size**: 2,494 bytes (2.44 KB)
- **Lines**: 64
- **Words**: 264
- **Characters**: 2,494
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

import requests
from .oauth import OAuthClient, UserInfo


class GithubOAuthClient(OAuthClient):
    def __init__(self, config):
        """
        Initialize the GithubOAuthClient with the provider's configuration.
        """
        config.update({
            "authorization_url": "https://github.com/login/oauth/authorize",
            "token_url": "https://github.com/login/oauth/access_token",
            "userinfo_url": "https://api.github.com/user",
            "scope": "user:email"
        })
        super().__init__(config)


    def fetch_user_info(self, access_token, **kwargs):
        """
        Fetch GitHub user info.
        """
        user_info = {}
        try:
            headers = {"Authorization": f"Bearer {access_token}"}
            # user info
            response = requests.get(self.userinfo_url, headers=headers, timeout=self.http_request_timeout)
            response.raise_for_status()
            user_info.update(response.json())
            # email info
            response = requests.get(self.userinfo_url+"/emails", headers=headers, timeout=self.http_request_timeout)
            response.raise_for_status()
            email_info = response.json()
            user_info["email"] = next(
                (email for email in email_info if email["primary"]), None
            )["email"]
            return self.normalize_user_info(user_info)
        except requests.exceptions.RequestException as e:
            raise ValueError(f"Failed to fetch github user info: {e}")


    def normalize_user_info(self, user_info):
        email = user_info.get("email")
        username = user_info.get("login", str(email).split("@")[0])
        nickname = user_info.get("name", username)
        avatar_url = user_info.get("avatar_url", "")
        return UserInfo(email=email, username=username, nickname=nickname, avatar_url=avatar_url)

```

## High-Level Overview

This is a Python Source Code located at `api/apps/auth/github.py`.

Contains 1 class(es) and 3 function(s)/method(s).

## Structure Analysis

**Classes** (1): GithubOAuthClient
**Top-level Functions** (3): __init__, fetch_user_info, normalize_user_info

## Detailed Component Breakdown

### Class: `GithubOAuthClient`

Methods (3): __init__, fetch_user_info, normalize_user_info


## Dependencies & Imports

- `OAuthClient`
- `requests`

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

- Potential test files: `api/apps/auth/github_test.py`, `api/apps/auth/github.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [github.py_kw.md](./github.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.429619*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
