# File Documentation: txt_parser.py

## File Metadata
- **Path**: `deepdoc/parser/txt_parser.py`
- **Type**: Python Source Code
- **Size**: 2,220 bytes (2.17 KB)
- **Lines**: 65
- **Words**: 277
- **Characters**: 2,204
- **Last Modified**: 2025-11-19T02:13:23.774577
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

import re

from deepdoc.parser.utils import get_text
from common.token_utils import num_tokens_from_string


class RAGFlowTxtParser:
    def __call__(self, fnm, binary=None, chunk_token_num=128, delimiter="\n!?;。；！？"):
        txt = get_text(fnm, binary)
        return self.parser_txt(txt, chunk_token_num, delimiter)

    @classmethod
    def parser_txt(cls, txt, chunk_token_num=128, delimiter="\n!?;。；！？"):
        if not isinstance(txt, str):
            raise TypeError("txt type should be str!")
        cks = [""]
        tk_nums = [0]
        delimiter = delimiter.encode('utf-8').decode('unicode_escape').encode('latin1').decode('utf-8')

        def add_chunk(t):
            nonlocal cks, tk_nums, delimiter
            tnum = num_tokens_from_string(t)
            if tk_nums[-1] > chunk_token_num:
                cks.append(t)
                tk_nums.append(tnum)
            else:
                cks[-1] += t
                tk_nums[-1] += tnum

        dels = []
        s = 0
        for m in re.finditer(r"`([^`]+)`", delimiter, re.I):
            f, t = m.span()
            dels.append(m.group(1))
            dels.extend(list(delimiter[s: f]))
            s = t
        if s < len(delimiter):
            dels.extend(list(delimiter[s:]))
        dels = [re.escape(d) for d in dels if d]
        dels = [d for d in dels if d]
        dels = "|".join(dels)
        secs = re.split(r"(%s)" % dels, txt)
        for sec in secs:
            if re.match(f"^{dels}$", sec):
                continue
            add_chunk(sec)

        return [[c, ""] for c in cks]

```

## High-Level Overview

This is a Python Source Code located at `deepdoc/parser/txt_parser.py`.

Contains 1 class(es) and 3 function(s)/method(s).

## Structure Analysis

**Classes** (1): RAGFlowTxtParser
**Top-level Functions** (3): __call__, parser_txt, add_chunk

## Detailed Component Breakdown

### Class: `RAGFlowTxtParser`

Methods (3): __call__, parser_txt, add_chunk


## Dependencies & Imports

- `common.token_utils`
- `deepdoc.parser.utils`
- `re`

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

- Potential test files: `deepdoc/parser/txt_parser_test.py`, `deepdoc/parser/txt_parser.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [txt_parser.py_kw.md](./txt_parser.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.119775*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
