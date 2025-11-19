# Documentation: wait-for-it-http.sh

**Path**: `sandbox/scripts/wait-for-it-http.sh`  
**Lines**: 32  
**Size**: 909 bytes  
**Type**: .sh  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 755

## Original Source Code

```sh
#!/bin/bash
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

url=$1
timeout=${2:-15}
quiet=${3:-0}

for i in $(seq "$timeout"); do
  if curl -fs "$url" >/dev/null; then
    [[ "$quiet" -ne 1 ]] && echo "✔ $url is healthy after $i seconds"
    exit 0
  fi
  sleep 1
done

echo "✖ Timeout after $timeout seconds waiting for $url"
exit 1

```

## Overview

File with 32 lines and 909 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `sandbox/scripts/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_wait-for-it-http.sh`, `wait-for-it-http_test.sh`