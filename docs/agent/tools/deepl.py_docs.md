# File Documentation: deepl.py

## File Metadata
- **Path**: `agent/tools/deepl.py`
- **Type**: Python Source Code
- **Size**: 2,668 bytes (2.61 KB)
- **Lines**: 69
- **Words**: 299
- **Characters**: 2,668
- **Last Modified**: 2025-11-19T02:13:23.710576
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
from abc import ABC
from agent.component.base import ComponentBase, ComponentParamBase
import deepl


class DeepLParam(ComponentParamBase):
    """
    Define the DeepL component parameters.
    """

    def __init__(self):
        super().__init__()
        self.auth_key = "xxx"
        self.parameters = []
        self.source_lang = 'ZH'
        self.target_lang = 'EN-GB'

    def check(self):
        self.check_positive_integer(self.top_n, "Top N")
        self.check_valid_value(self.source_lang, "Source language",
                               ['AR', 'BG', 'CS', 'DA', 'DE', 'EL', 'EN', 'ES', 'ET', 'FI', 'FR', 'HU', 'ID', 'IT',
                                'JA', 'KO', 'LT', 'LV', 'NB', 'NL', 'PL', 'PT', 'RO', 'RU', 'SK', 'SL', 'SV', 'TR',
                                'UK', 'ZH'])
        self.check_valid_value(self.target_lang, "Target language",
                               ['AR', 'BG', 'CS', 'DA', 'DE', 'EL', 'EN-GB', 'EN-US', 'ES', 'ET', 'FI', 'FR', 'HU',
                                'ID', 'IT', 'JA', 'KO', 'LT', 'LV', 'NB', 'NL', 'PL', 'PT-BR', 'PT-PT', 'RO', 'RU',
                                'SK', 'SL', 'SV', 'TR', 'UK', 'ZH'])


class DeepL(ComponentBase, ABC):
    component_name = "DeepL"

    def _run(self, history, **kwargs):
        if self.check_if_canceled("DeepL processing"):
            return
        ans = self.get_input()
        ans = " - ".join(ans["content"]) if "content" in ans else ""
        if not ans:
            return DeepL.be_output("")

        if self.check_if_canceled("DeepL processing"):
            return

        try:
            translator = deepl.Translator(self._param.auth_key)
            result = translator.translate_text(ans, source_lang=self._param.source_lang,
                                               target_lang=self._param.target_lang)

            return DeepL.be_output(result.text)
        except Exception as e:
            if self.check_if_canceled("DeepL processing"):
                return
            DeepL.be_output("**Error**:" + str(e))

```

## High-Level Overview

This is a Python Source Code located at `agent/tools/deepl.py`.

Contains 2 class(es) and 3 function(s)/method(s).

## Structure Analysis

**Classes** (2): DeepLParam, DeepL
**Top-level Functions** (3): __init__, check, _run

## Detailed Component Breakdown

### Class: `DeepLParam`

Methods (2): __init__, check

### Class: `DeepL`

Methods (1): _run


## Dependencies & Imports

- `abc`
- `agent.component.base`
- `deepl`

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

- Potential test files: `agent/tools/deepl_test.py`, `agent/tools/deepl.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [deepl.py_kw.md](./deepl.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.368381*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
