# File Documentation: langfuse_service.py

## File Metadata
- **Path**: `api/db/services/langfuse_service.py`
- **Type**: Python Source Code
- **Size**: 2,799 bytes (2.73 KB)
- **Lines**: 77
- **Words**: 308
- **Characters**: 2,799
- **Last Modified**: 2025-11-19T02:13:23.732576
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

from datetime import datetime

import peewee

from api.db.db_models import DB, TenantLangfuse
from api.db.services.common_service import CommonService
from common.time_utils import current_timestamp, datetime_format


class TenantLangfuseService(CommonService):
    """
    All methods that modify the status should be enclosed within a DB.atomic() context to ensure atomicity
    and maintain data integrity in case of errors during execution.
    """

    model = TenantLangfuse

    @classmethod
    @DB.connection_context()
    def filter_by_tenant(cls, tenant_id):
        fields = [cls.model.tenant_id, cls.model.host, cls.model.secret_key, cls.model.public_key]
        try:
            keys = cls.model.select(*fields).where(cls.model.tenant_id == tenant_id).first()
            return keys
        except peewee.DoesNotExist:
            return None

    @classmethod
    @DB.connection_context()
    def filter_by_tenant_with_info(cls, tenant_id):
        fields = [cls.model.tenant_id, cls.model.host, cls.model.secret_key, cls.model.public_key]
        try:
            keys = cls.model.select(*fields).where(cls.model.tenant_id == tenant_id).dicts().first()
            return keys
        except peewee.DoesNotExist:
            return None

    @classmethod
    @DB.connection_context()
    def delete_ty_tenant_id(cls, tenant_id):
        return cls.model.delete().where(cls.model.tenant_id == tenant_id).execute()

    @classmethod
    def update_by_tenant(cls, tenant_id, langfuse_keys):
        langfuse_keys["update_time"] = current_timestamp()
        langfuse_keys["update_date"] = datetime_format(datetime.now())
        return cls.model.update(**langfuse_keys).where(cls.model.tenant_id == tenant_id).execute()

    @classmethod
    def save(cls, **kwargs):
        kwargs["create_time"] = current_timestamp()
        kwargs["create_date"] = datetime_format(datetime.now())
        kwargs["update_time"] = current_timestamp()
        kwargs["update_date"] = datetime_format(datetime.now())
        obj = cls.model.create(**kwargs)
        return obj

    @classmethod
    def delete_model(cls, langfuse_model):
        langfuse_model.delete_instance()

```

## High-Level Overview

This is a Python Source Code located at `api/db/services/langfuse_service.py`.

Contains 1 class(es) and 6 function(s)/method(s).

## Structure Analysis

**Classes** (1): TenantLangfuseService
**Top-level Functions** (6): filter_by_tenant, filter_by_tenant_with_info, delete_ty_tenant_id, update_by_tenant, save, delete_model

## Detailed Component Breakdown

### Class: `TenantLangfuseService`

Methods (6): filter_by_tenant, filter_by_tenant_with_info, delete_ty_tenant_id, update_by_tenant, save, delete_model


## Dependencies & Imports

- `api.db.db_models`
- `api.db.services.common_service`
- `common.time_utils`
- `datetime`
- `peewee`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Potential test files: `api/db/services/langfuse_service_test.py`, `api/db/services/langfuse_service.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

16 keywords identified. See [langfuse_service.py_kw.md](./langfuse_service.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.625249*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
