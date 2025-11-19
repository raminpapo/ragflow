# File Documentation: base64_image.py

## File Metadata
- **Path**: `rag/utils/base64_image.py`
- **Type**: Python Source Code
- **Size**: 2,880 bytes (2.81 KB)
- **Lines**: 76
- **Words**: 312
- **Characters**: 2,880
- **Last Modified**: 2025-11-19T02:13:23.915578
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

import base64
import logging
from functools import partial
from io import BytesIO

from PIL import Image

test_image_base64 = "iVBORw0KGgoAAAANSUhEUgAAAGQAAABkCAIAAAD/gAIDAAAA6ElEQVR4nO3QwQ3AIBDAsIP9d25XIC+EZE8QZc18w5l9O+AlZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBWYFZgVmBT+IYAHHLHkdEgAAAABJRU5ErkJggg=="
test_image = base64.b64decode(test_image_base64)


async def image2id(d: dict, storage_put_func: partial, objname:str, bucket:str="imagetemps"):
    import logging
    from io import BytesIO
    import trio
    from rag.svr.task_executor import minio_limiter
    if "image" not in d:
        return
    if not d["image"]:
        del d["image"]
        return

    with BytesIO() as output_buffer:
        if isinstance(d["image"], bytes):
            output_buffer.write(d["image"])
            output_buffer.seek(0)
        else:
            # If the image is in RGBA mode, convert it to RGB mode before saving it in JPEG format.
            if d["image"].mode in ("RGBA", "P"):
                converted_image = d["image"].convert("RGB")
                d["image"] = converted_image
            try:
                d["image"].save(output_buffer, format='JPEG')
            except OSError as e:
                logging.warning(
                    "Saving image exception, ignore: {}".format(str(e)))

        async with minio_limiter:
            await trio.to_thread.run_sync(lambda: storage_put_func(bucket=bucket, fnm=objname, binary=output_buffer.getvalue()))
        d["img_id"] = f"{bucket}-{objname}"
        if not isinstance(d["image"], bytes):
            d["image"].close()
        del d["image"]  # Remove image reference


def id2image(image_id:str|None, storage_get_func: partial):
    if not image_id:
        return
    arr = image_id.split("-")
    if len(arr) != 2:
        return
    bkt, nm = image_id.split("-")
    try:
        blob = storage_get_func(bucket=bkt, filename=nm)
        if not blob:
            return
        return Image.open(BytesIO(blob))
    except Exception as e:
        logging.exception(e)

```

## High-Level Overview

This is a Python Source Code located at `rag/utils/base64_image.py`.

## Structure Analysis

**Top-level Functions** (1): id2image

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `PIL`
- `base64`
- `functools`
- `io`
- `logging`
- `rag.svr.task_executor`
- `trio`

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

- Potential test files: `rag/utils/base64_image_test.py`, `rag/utils/base64_image.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [base64_image.py_kw.md](./base64_image.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.853283*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
