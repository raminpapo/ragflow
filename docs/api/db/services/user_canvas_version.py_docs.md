# File Documentation: user_canvas_version.py

## File Metadata
- **Path**: `api/db/services/user_canvas_version.py`
- **Type**: Python Source Code
- **Size**: 2,110 bytes (2.06 KB)
- **Lines**: 62
- **Words**: 179
- **Characters**: 2,110
- **Last Modified**: 2025-11-19T02:13:23.734576
- **Extension**: `.py`

## Original Source

```python
from api.db.db_models import UserCanvasVersion, DB
from api.db.services.common_service import CommonService
from peewee import DoesNotExist


class UserCanvasVersionService(CommonService):
    model = UserCanvasVersion

    @classmethod
    @DB.connection_context()
    def list_by_canvas_id(cls, user_canvas_id):
        try:
            user_canvas_version = cls.model.select(
                *[cls.model.id,
                  cls.model.create_time,
                  cls.model.title,
                  cls.model.create_date,
                  cls.model.update_date,
                  cls.model.user_canvas_id,
                  cls.model.update_time]
            ).where(cls.model.user_canvas_id == user_canvas_id)
            return user_canvas_version
        except DoesNotExist:
            return None
        except Exception:
            return None

    @classmethod
    @DB.connection_context()
    def get_all_canvas_version_by_canvas_ids(cls, canvas_ids):
        fields = [cls.model.id]
        versions = cls.model.select(*fields).where(cls.model.user_canvas_id.in_(canvas_ids))
        versions.order_by(cls.model.create_time.asc())
        offset, limit = 0, 100
        res = []
        while True:
            version_batch = versions.offset(offset).limit(limit)
            _temp = list(version_batch.dicts())
            if not _temp:
                break
            res.extend(_temp)
            offset += limit
        return res

    @classmethod
    @DB.connection_context()
    def delete_all_versions(cls, user_canvas_id):
        try:
            user_canvas_version = cls.model.select().where(cls.model.user_canvas_id == user_canvas_id).order_by(
                cls.model.create_time.desc())
            if user_canvas_version.count() > 20:
                delete_ids = []
                for i in range(20, user_canvas_version.count()):
                    delete_ids.append(user_canvas_version[i].id)

                cls.delete_by_ids(delete_ids)
            return True
        except DoesNotExist:
            return None
        except Exception:
            return None

```

## High-Level Overview

This is a Python Source Code located at `api/db/services/user_canvas_version.py`.

Contains 1 class(es) and 3 function(s)/method(s).

## Structure Analysis

**Classes** (1): UserCanvasVersionService
**Top-level Functions** (3): list_by_canvas_id, get_all_canvas_version_by_canvas_ids, delete_all_versions

## Detailed Component Breakdown

### Class: `UserCanvasVersionService`

Methods (3): list_by_canvas_id, get_all_canvas_version_by_canvas_ids, delete_all_versions


## Dependencies & Imports

- `api.db.db_models`
- `api.db.services.common_service`
- `peewee`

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

- Potential test files: `api/db/services/user_canvas_version_test.py`, `api/db/services/user_canvas_version.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [user_canvas_version.py_kw.md](./user_canvas_version.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.651624*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
