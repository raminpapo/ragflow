# File Documentation: dataset_example.sh

## File Metadata
- **Path**: `example/http/dataset_example.sh`
- **Type**: Shell Script
- **Size**: 1,802 bytes (1.76 KB)
- **Lines**: 53
- **Words**: 214
- **Characters**: 1,802
- **Last Modified**: 2025-11-19T02:13:23.806577
- **Extension**: `.sh`

## Original Source

```bash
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

# Create a dataset
echo -e "\n-- Create a dataset"
curl --request POST \
     --url http://localhost:9380/api/v1/datasets \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer ragflow-IzZmY1MGVhYTBhMjExZWZiYTdjMDI0Mm' \
     --data '{
      "name": "test"
      }'

# Update the dataset
echo -e "\n-- Update the dataset"
curl --request PUT \
     --url http://localhost:9380/api/v1/datasets/2e898768a0bc11efb46a0242ac120006 \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer ragflow-IzZmY1MGVhYTBhMjExZWZiYTdjMDI0Mm' \
     --data '
     {
          "name": "updated_dataset"
     }'

# List datasets
echo -e "\n-- List datasets"
curl --request GET \
     --url http://127.0.0.1:9380/api/v1/datasets \
     --header 'Authorization: Bearer ragflow-IzZmY1MGVhYTBhMjExZWZiYTdjMDI0Mm'

# Delete datasets
echo -e "\n-- Delete datasets"
curl --request DELETE \
     --url http://localhost:9380/api/v1/datasets \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer ragflow-IzZmY1MGVhYTBhMjExZWZiYTdjMDI0Mm' \
     --data '{
     "ids": ["301298b8a0bc11efa0440242ac120006"]
     }'

```

## High-Level Overview

This is a Shell Script located at `example/http/dataset_example.sh`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `example/http/dataset_example.sh`, `example/http/dataset_example.sh`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [dataset_example.sh_kw.md](./dataset_example.sh_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.389068*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
