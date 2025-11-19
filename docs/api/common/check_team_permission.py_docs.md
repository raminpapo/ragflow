# File Documentation: check_team_permission.py

## File Metadata
- **Path**: `api/common/check_team_permission.py`
- **Type**: Python Source Code
- **Size**: 1,897 bytes (1.85 KB)
- **Lines**: 60
- **Words**: 230
- **Characters**: 1,897
- **Last Modified**: 2025-11-19T02:13:23.725576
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


from api.db import TenantPermission
from api.db.db_models import File, Knowledgebase
from api.db.services.file_service import FileService
from api.db.services.knowledgebase_service import KnowledgebaseService
from api.db.services.user_service import TenantService


def check_kb_team_permission(kb: dict | Knowledgebase, other: str) -> bool:
    kb = kb.to_dict() if isinstance(kb, Knowledgebase) else kb

    kb_tenant_id = kb["tenant_id"]

    if kb_tenant_id == other:
        return True

    if kb["permission"] != TenantPermission.TEAM:
        return False

    joined_tenants = TenantService.get_joined_tenants_by_user_id(other)
    return any(tenant["tenant_id"] == kb_tenant_id for tenant in joined_tenants)


def check_file_team_permission(file: dict | File, other: str) -> bool:
    file = file.to_dict() if isinstance(file, File) else file

    file_tenant_id = file["tenant_id"]
    if file_tenant_id == other:
        return True

    file_id = file["id"]

    kb_ids = [kb_info["kb_id"] for kb_info in FileService.get_kb_id_by_file_id(file_id)]

    for kb_id in kb_ids:
        ok, kb = KnowledgebaseService.get_by_id(kb_id)
        if not ok:
            continue

        if check_kb_team_permission(kb, other):
            return True

    return False

```

## High-Level Overview

This is a Python Source Code located at `api/common/check_team_permission.py`.

## Structure Analysis

**Top-level Functions** (2): check_kb_team_permission, check_file_team_permission

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `api.db.db_models`
- `api.db.services.file_service`
- `api.db.services.knowledgebase_service`
- `api.db.services.user_service`
- `api.db`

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

- Potential test files: `api/common/check_team_permission_test.py`, `api/common/check_team_permission.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [check_team_permission.py_kw.md](./check_team_permission.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.536639*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
