# File Documentation: runtime_config.py

## File Metadata
- **Path**: `api/db/runtime_config.py`
- **Type**: Python Source Code
- **Size**: 1,536 bytes (1.50 KB)
- **Lines**: 55
- **Words**: 183
- **Characters**: 1,536
- **Last Modified**: 2025-11-19T02:13:23.728576
- **Extension**: `.py`

## Original Source

```python
#
#  Copyright 2024 The InfiniFlow Authors. All Rights Reserved.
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
from common.versions import get_ragflow_version
from .reload_config_base import ReloadConfigBase


class RuntimeConfig(ReloadConfigBase):
    DEBUG = None
    WORK_MODE = None
    HTTP_PORT = None
    JOB_SERVER_HOST = None
    JOB_SERVER_VIP = None
    ENV = dict()
    SERVICE_DB = None
    LOAD_CONFIG_MANAGER = False

    @classmethod
    def init_config(cls, **kwargs):
        for k, v in kwargs.items():
            if hasattr(cls, k):
                setattr(cls, k, v)

    @classmethod
    def init_env(cls):
        cls.ENV.update({"version": get_ragflow_version()})

    @classmethod
    def load_config_manager(cls):
        cls.LOAD_CONFIG_MANAGER = True

    @classmethod
    def get_env(cls, key):
        return cls.ENV.get(key, None)

    @classmethod
    def get_all_env(cls):
        return cls.ENV

    @classmethod
    def set_service_db(cls, service_db):
        cls.SERVICE_DB = service_db

```

## High-Level Overview

This is a Python Source Code located at `api/db/runtime_config.py`.

Contains 1 class(es) and 6 function(s)/method(s).

## Structure Analysis

**Classes** (1): RuntimeConfig
**Top-level Functions** (6): init_config, init_env, load_config_manager, get_env, get_all_env, set_service_db

## Detailed Component Breakdown

### Class: `RuntimeConfig`

Methods (6): init_config, init_env, load_config_manager, get_env, get_all_env, set_service_db


## Dependencies & Imports

- `ReloadConfigBase`
- `common.versions`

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

- Potential test files: `api/db/runtime_config_test.py`, `api/db/runtime_config.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [runtime_config.py_kw.md](./runtime_config.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.567717*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
