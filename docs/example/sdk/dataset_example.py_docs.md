# File Documentation: dataset_example.py

## File Metadata
- **Path**: `example/sdk/dataset_example.py`
- **Type**: Python Source Code
- **Size**: 1,568 bytes (1.53 KB)
- **Lines**: 54
- **Words**: 190
- **Characters**: 1,568
- **Last Modified**: 2025-11-19T02:13:23.807577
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

'''
The example is about CRUD operations (Create, Read, Update, Delete) on a dataset.
'''

from ragflow_sdk import RAGFlow
import sys

HOST_ADDRESS = "http://127.0.0.1"
API_KEY = "ragflow-IzZmY1MGVhYTBhMjExZWZiYTdjMDI0Mm"

try:
    # create a ragflow instance
    ragflow_instance = RAGFlow(api_key=API_KEY, base_url=HOST_ADDRESS)

    # crate a dataset instance
    dataset_instance = ragflow_instance.create_dataset(name="dataset_instance")

    # update the dataset instance
    updated_message = {"name":"updated_dataset"}
    updated_dataset = dataset_instance.update(updated_message)

    # get the dataset (list datasets)
    print(dataset_instance)
    print(updated_dataset)

    # delete the dataset (delete datasets)
    to_be_deleted_datasets = [dataset_instance.id]
    ragflow_instance.delete_datasets(ids=to_be_deleted_datasets)

    print("test done")
    sys.exit(0)

except Exception as e:
    print(str(e))
    sys.exit(-1)



```

## High-Level Overview

This is a Python Source Code located at `example/sdk/dataset_example.py`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `ragflow_sdk`
- `sys`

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

- Potential test files: `example/sdk/dataset_example_test.py`, `example/sdk/dataset_example.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [dataset_example.py_kw.md](./dataset_example.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.390882*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
