# File Documentation: check_comment_ascii.py

## File Metadata
- **Path**: `check_comment_ascii.py`
- **Type**: Python Source Code
- **Size**: 1,301 bytes (1.27 KB)
- **Lines**: 49
- **Words**: 178
- **Characters**: 1,301
- **Last Modified**: 2025-11-19T02:13:23.741576
- **Extension**: `.py`

## Original Source

```python
#!/usr/bin/env python3

"""
Check whether given python files contain non-ASCII comments.

How to check the whole git repo:

```
$ git ls-files -z -- '*.py' | xargs -0 python3 check_comment_ascii.py
```
"""

import sys
import tokenize
import ast
import pathlib
import re

ASCII = re.compile(r"^[\n -~]*\Z")  # Printable ASCII + newline


def check(src: str, name: str) -> int:
    """
    docstring line 1
    docstring line 2
    """
    ok = 1
    # A common comment begins with `#`
    with tokenize.open(src) as fp:
        for tk in tokenize.generate_tokens(fp.readline):
            if tk.type == tokenize.COMMENT and not ASCII.fullmatch(tk.string):
                print(f"{name}:{tk.start[0]}: non-ASCII comment: {tk.string}")
                ok = 0
    # A docstring begins and ends with `'''`
    for node in ast.walk(ast.parse(pathlib.Path(src).read_text(), filename=name)):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.Module)):
            if (doc := ast.get_docstring(node)) and not ASCII.fullmatch(doc):
                print(f"{name}:{node.lineno}: non-ASCII docstring: {doc}")
                ok = 0
    return ok


if __name__ == "__main__":
    status = 0
    for file in sys.argv[1:]:
        if not check(file, file):
            status = 1
    sys.exit(status)

```

## High-Level Overview

This is a Python Source Code located at `check_comment_ascii.py`.

## Structure Analysis

**Top-level Functions** (1): check

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `ast`
- `pathlib`
- `re`
- `sys`
- `tokenize`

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

- Potential test files: `check_comment_ascii_test.py`, `check_comment_ascii.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [check_comment_ascii.py_kw.md](./check_comment_ascii.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.701798*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
