# File Documentation: file2document_service.py

## File Metadata
- **Path**: `api/db/services/file2document_service.py`
- **Type**: Python Source Code
- **Size**: 3,547 bytes (3.46 KB)
- **Lines**: 97
- **Words**: 395
- **Characters**: 3,547
- **Last Modified**: 2025-11-19T02:13:23.731576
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
from datetime import datetime

from common.constants import FileSource
from api.db.db_models import DB
from api.db.db_models import File, File2Document
from api.db.services.common_service import CommonService
from api.db.services.document_service import DocumentService
from common.time_utils import current_timestamp, datetime_format


class File2DocumentService(CommonService):
    model = File2Document

    @classmethod
    @DB.connection_context()
    def get_by_file_id(cls, file_id):
        objs = cls.model.select().where(cls.model.file_id == file_id)
        return objs

    @classmethod
    @DB.connection_context()
    def get_by_document_id(cls, document_id):
        objs = cls.model.select().where(cls.model.document_id == document_id)
        return objs

    @classmethod
    @DB.connection_context()
    def get_by_document_ids(cls, document_ids):
        objs = cls.model.select().where(cls.model.document_id.in_(document_ids))
        return list(objs.dicts())

    @classmethod
    @DB.connection_context()
    def insert(cls, obj):
        if not cls.save(**obj):
            raise RuntimeError("Database error (File)!")
        return File2Document(**obj)

    @classmethod
    @DB.connection_context()
    def delete_by_file_id(cls, file_id):
        return cls.model.delete().where(cls.model.file_id == file_id).execute()

    @classmethod
    @DB.connection_context()
    def delete_by_document_ids_or_file_ids(cls, document_ids, file_ids):
        if not document_ids:
            return cls.model.delete().where(cls.model.file_id.in_(file_ids)).execute()
        elif not file_ids:
            return cls.model.delete().where(cls.model.document_id.in_(document_ids)).execute()
        return cls.model.delete().where(cls.model.document_id.in_(document_ids) | cls.model.file_id.in_(file_ids)).execute()

    @classmethod
    @DB.connection_context()
    def delete_by_document_id(cls, doc_id):
        return cls.model.delete().where(cls.model.document_id == doc_id).execute()

    @classmethod
    @DB.connection_context()
    def update_by_file_id(cls, file_id, obj):
        obj["update_time"] = current_timestamp()
        obj["update_date"] = datetime_format(datetime.now())
        cls.model.update(obj).where(cls.model.id == file_id).execute()
        return File2Document(**obj)

    @classmethod
    @DB.connection_context()
    def get_storage_address(cls, doc_id=None, file_id=None):
        if doc_id:
            f2d = cls.get_by_document_id(doc_id)
        else:
            f2d = cls.get_by_file_id(file_id)
        if f2d:
            file = File.get_by_id(f2d[0].file_id)
            if not file.source_type or file.source_type == FileSource.LOCAL:
                return file.parent_id, file.location
            doc_id = f2d[0].document_id

        assert doc_id, "please specify doc_id"
        e, doc = DocumentService.get_by_id(doc_id)
        return doc.kb_id, doc.location

```

## High-Level Overview

This is a Python Source Code located at `api/db/services/file2document_service.py`.

Contains 1 class(es) and 9 function(s)/method(s).

## Structure Analysis

**Classes** (1): File2DocumentService
**Top-level Functions** (9): get_by_file_id, get_by_document_id, get_by_document_ids, insert, delete_by_file_id, delete_by_document_ids_or_file_ids, delete_by_document_id, update_by_file_id, get_storage_address

## Detailed Component Breakdown

### Class: `File2DocumentService`

Methods (9): get_by_file_id, get_by_document_id, get_by_document_ids, insert, delete_by_file_id, delete_by_document_ids_or_file_ids, delete_by_document_id, update_by_file_id, get_storage_address


## Dependencies & Imports

- `api.db.db_models`
- `api.db.services.common_service`
- `api.db.services.document_service`
- `common.constants`
- `common.time_utils`
- `datetime`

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

- Potential test files: `api/db/services/file2document_service_test.py`, `api/db/services/file2document_service.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

21 keywords identified. See [file2document_service.py_kw.md](./file2document_service.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.610855*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
