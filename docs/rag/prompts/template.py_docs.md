# File Documentation: template.py

## File Metadata
- **Path**: `rag/prompts/template.py`
- **Type**: Python Source Code
- **Size**: 504 bytes (0.49 KB)
- **Lines**: 21
- **Words**: 64
- **Characters**: 504
- **Last Modified**: 2025-11-19T02:13:23.851578
- **Extension**: `.py`

## Original Source

```python
import os


PROMPT_DIR = os.path.dirname(__file__)

_loaded_prompts = {}


def load_prompt(name: str) -> str:
    if name in _loaded_prompts:
        return _loaded_prompts[name]

    path = os.path.join(PROMPT_DIR, f"{name}.md")
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Prompt file '{name}.md' not found in prompts/ directory.")

    with open(path, "r", encoding="utf-8") as f:
        content = f.read().strip()
        _loaded_prompts[name] = content
        return content

```

## High-Level Overview

This is a Python Source Code located at `rag/prompts/template.py`.

## Structure Analysis

**Top-level Functions** (1): load_prompt

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `os`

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

- Potential test files: `rag/prompts/template_test.py`, `rag/prompts/template.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [template.py_kw.md](./template.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.843072*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
