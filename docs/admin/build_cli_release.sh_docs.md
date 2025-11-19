# File Documentation: build_cli_release.sh

## File Metadata
- **Path**: `admin/build_cli_release.sh`
- **Type**: Shell Script
- **Size**: 1,109 bytes (1.08 KB)
- **Lines**: 47
- **Words**: 130
- **Characters**: 1,083
- **Last Modified**: 2025-11-19T02:13:23.658575
- **Extension**: `.sh`

## Original Source

```bash
#!/bin/bash

set -e

echo "🚀 Start building..."
echo "================================"

PROJECT_NAME="ragflow-cli"

RELEASE_DIR="release"
BUILD_DIR="dist"
SOURCE_DIR="src"
PACKAGE_DIR="ragflow_cli"

echo "🧹 Clean old build folder..."
rm -rf release/

echo "📁 Prepare source code..."
mkdir release/$PROJECT_NAME/$SOURCE_DIR -p
cp pyproject.toml release/$PROJECT_NAME/pyproject.toml
cp README.md release/$PROJECT_NAME/README.md

mkdir release/$PROJECT_NAME/$SOURCE_DIR/$PACKAGE_DIR -p
cp admin_client.py release/$PROJECT_NAME/$SOURCE_DIR/$PACKAGE_DIR/admin_client.py

if [ -d "release/$PROJECT_NAME/$SOURCE_DIR" ]; then
    echo "✅ source dir: release/$PROJECT_NAME/$SOURCE_DIR"
else
    echo "❌ source dir not exist: release/$PROJECT_NAME/$SOURCE_DIR"
    exit 1
fi

echo "🔨 Make build file..."
cd release/$PROJECT_NAME
export PYTHONPATH=$(pwd)
python -m build

echo "✅ check build result..."
if [ -d "$BUILD_DIR" ]; then
    echo "📦 Package generated:"
    ls -la $BUILD_DIR/
else
    echo "❌ Build Failed: $BUILD_DIR not exist."
    exit 1
fi

echo "🎉 Build finished successfully!"
```

## High-Level Overview

This is a Shell Script located at `admin/build_cli_release.sh`.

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

- Potential test files: `admin/build_cli_release.sh`, `admin/build_cli_release.sh`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [build_cli_release.sh_kw.md](./build_cli_release.sh_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.091145*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
