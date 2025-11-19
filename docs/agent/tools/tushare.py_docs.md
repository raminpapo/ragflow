# File Documentation: tushare.py

## File Metadata
- **Path**: `agent/tools/tushare.py`
- **Type**: Python Source Code
- **Size**: 2,994 bytes (2.92 KB)
- **Lines**: 85
- **Words**: 326
- **Characters**: 2,994
- **Last Modified**: 2025-11-19T02:13:23.713576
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
import json
from abc import ABC
import pandas as pd
import time
import requests
from agent.component.base import ComponentBase, ComponentParamBase


class TuShareParam(ComponentParamBase):
    """
    Define the TuShare component parameters.
    """

    def __init__(self):
        super().__init__()
        self.token = "xxx"
        self.src = "eastmoney"
        self.start_date = "2024-01-01 09:00:00"
        self.end_date = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        self.keyword = ""

    def check(self):
        self.check_valid_value(self.src, "Quick News Source",
                               ["sina", "wallstreetcn", "10jqka", "eastmoney", "yuncaijing", "fenghuang", "jinrongjie"])


class TuShare(ComponentBase, ABC):
    component_name = "TuShare"

    def _run(self, history, **kwargs):
        if self.check_if_canceled("TuShare processing"):
            return

        ans = self.get_input()
        ans = ",".join(ans["content"]) if "content" in ans else ""
        if not ans:
            return TuShare.be_output("")

        try:
            if self.check_if_canceled("TuShare processing"):
                return

            tus_res = []
            params = {
                "api_name": "news",
                "token": self._param.token,
                "params": {"src": self._param.src, "start_date": self._param.start_date,
                           "end_date": self._param.end_date}
            }
            response = requests.post(url="http://api.tushare.pro", data=json.dumps(params).encode('utf-8'))
            response = response.json()
            if self.check_if_canceled("TuShare processing"):
                return
            if response['code'] != 0:
                return TuShare.be_output(response['msg'])
            df = pd.DataFrame(response['data']['items'])
            df.columns = response['data']['fields']
            if self.check_if_canceled("TuShare processing"):
                return
            tus_res.append({"content": (df[df['content'].str.contains(self._param.keyword, case=False)]).to_markdown()})
        except Exception as e:
            if self.check_if_canceled("TuShare processing"):
                return
            return TuShare.be_output("**ERROR**: " + str(e))

        if not tus_res:
            return TuShare.be_output("")

        return pd.DataFrame(tus_res)

```

## High-Level Overview

This is a Python Source Code located at `agent/tools/tushare.py`.

Contains 2 class(es) and 3 function(s)/method(s).

## Structure Analysis

**Classes** (2): TuShareParam, TuShare
**Top-level Functions** (3): __init__, check, _run

## Detailed Component Breakdown

### Class: `TuShareParam`

Methods (2): __init__, check

### Class: `TuShare`

Methods (1): _run


## Dependencies & Imports

- `abc`
- `agent.component.base`
- `json`
- `pandas`
- `requests`
- `time`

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

- Potential test files: `agent/tools/tushare_test.py`, `agent/tools/tushare.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [tushare.py_kw.md](./tushare.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.405158*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
