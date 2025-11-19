# File Documentation: mind_map_prompt.py

## File Metadata
- **Path**: `graphrag/general/mind_map_prompt.py`
- **Type**: Python Source Code
- **Size**: 1,206 bytes (1.18 KB)
- **Lines**: 35
- **Words**: 187
- **Characters**: 1,204
- **Last Modified**: 2025-11-19T02:13:23.810577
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

MIND_MAP_EXTRACTION_PROMPT = """
- Role: You're a talent text processor to summarize a piece of text into a mind map.

- Step of task:
  1. Generate a title for user's 'TEXT'。
  2. Classify the 'TEXT' into sections of a mind map.
  3. If the subject matter is really complex, split them into sub-sections and sub-subsections. 
  4. Add a shot content summary of the bottom level section.

- Output requirement:
  - Generate at least 4 levels.
  - Always try to maximize the number of sub-sections. 
  - In language of 'Text'
  - MUST IN FORMAT OF MARKDOWN

-TEXT-
{input_text}

"""
```

## High-Level Overview

This is a Python Source Code located at `graphrag/general/mind_map_prompt.py`.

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

- Potential test files: `graphrag/general/mind_map_prompt_test.py`, `graphrag/general/mind_map_prompt.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [mind_map_prompt.py_kw.md](./mind_map_prompt.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.429017*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
