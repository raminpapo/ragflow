# File Documentation: extractor.py

## File Metadata
- **Path**: `rag/flow/extractor/extractor.py`
- **Type**: Python Source Code
- **Size**: 2,305 bytes (2.25 KB)
- **Lines**: 64
- **Words**: 267
- **Characters**: 2,305
- **Last Modified**: 2025-11-19T02:13:23.836577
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
import random
from copy import deepcopy
from agent.component.llm import LLMParam, LLM
from rag.flow.base import ProcessBase, ProcessParamBase


class ExtractorParam(ProcessParamBase, LLMParam):
    def __init__(self):
        super().__init__()
        self.field_name = ""

    def check(self):
        super().check()
        self.check_empty(self.field_name, "Result Destination")


class Extractor(ProcessBase, LLM):
    component_name = "Extractor"

    async def _invoke(self, **kwargs):
        self.set_output("output_format", "chunks")
        self.callback(random.randint(1, 5) / 100.0, "Start to generate.")
        inputs = self.get_input_elements()
        chunks = []
        chunks_key = ""
        args = {}
        for k, v in inputs.items():
            args[k] = v["value"]
            if isinstance(args[k], list):
                chunks = deepcopy(args[k])
                chunks_key = k

        if chunks:
            prog = 0
            for i, ck in enumerate(chunks):
                args[chunks_key] = ck["text"]
                msg, sys_prompt = self._sys_prompt_and_msg([], args)
                msg.insert(0, {"role": "system", "content": sys_prompt})
                ck[self._param.field_name] = self._generate(msg)
                prog += 1./len(chunks)
                if i % (len(chunks)//100+1) == 1:
                    self.callback(prog, f"{i+1} / {len(chunks)}")
            self.set_output("chunks", chunks)
        else:
            msg, sys_prompt = self._sys_prompt_and_msg([], args)
            msg.insert(0, {"role": "system", "content": sys_prompt})
            self.set_output("chunks", [{self._param.field_name: self._generate(msg)}])



```

## High-Level Overview

This is a Python Source Code located at `rag/flow/extractor/extractor.py`.

Contains 2 class(es) and 2 function(s)/method(s).

## Structure Analysis

**Classes** (2): ExtractorParam, Extractor
**Top-level Functions** (2): __init__, check

## Detailed Component Breakdown

### Class: `ExtractorParam`

Methods (2): __init__, check

### Class: `Extractor`

Methods (1): _invoke


## Dependencies & Imports

- `agent.component.llm`
- `copy`
- `rag.flow.base`
- `random`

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

- Potential test files: `rag/flow/extractor/extractor_test.py`, `rag/flow/extractor/extractor.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [extractor.py_kw.md](./extractor.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.649227*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
