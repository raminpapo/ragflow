# File Documentation: stop.sh

## File Metadata
- **Path**: `sandbox/scripts/stop.sh`
- **Type**: Shell Script
- **Size**: 1,239 bytes (1.21 KB)
- **Lines**: 41
- **Words**: 173
- **Characters**: 1,221
- **Last Modified**: 2025-11-19T02:13:23.951579
- **Extension**: `.sh`

## Original Source

```bash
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

set -e

BASE_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$BASE_DIR"

echo "🛑 Stopping all services..."
docker compose down

echo "🧹 Deleting sandbox containers..."
if [ -f .env ]; then
  source .env
  for i in $(seq 0 $((SANDBOX_EXECUTOR_MANAGER_POOL_SIZE - 1))); do
    echo "🧹 Deleting sandbox_python_$i..."
    docker rm -f "sandbox_python_$i" >/dev/null 2>&1 || true

    echo "🧹 Deleting sandbox_nodejs_$i..."
    docker rm -f "sandbox_nodejs_$i" >/dev/null 2>&1 || true
  done
else
  echo "⚠️ .env not found, skipping container cleanup"
fi

echo "✅ Stopping and cleanup complete"

```

## High-Level Overview

This is a Shell Script located at `sandbox/scripts/stop.sh`.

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

- Potential test files: `sandbox/scripts/stop.sh`, `sandbox/scripts/stop.sh`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [stop.sh_kw.md](./stop.sh_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.969343*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
