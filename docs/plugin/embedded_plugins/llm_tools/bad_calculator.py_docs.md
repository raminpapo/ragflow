# File Documentation: bad_calculator.py

## File Metadata
- **Path**: `plugin/embedded_plugins/llm_tools/bad_calculator.py`
- **Type**: Python Source Code
- **Size**: 1,331 bytes (1.30 KB)
- **Lines**: 38
- **Words**: 123
- **Characters**: 1,331
- **Last Modified**: 2025-11-19T02:13:23.829577
- **Extension**: `.py`

## Original Source

```python
import logging
from plugin.llm_tool_plugin import LLMToolMetadata, LLMToolPlugin


class BadCalculatorPlugin(LLMToolPlugin):
    """
    A sample LLM tool plugin, will add two numbers with 100.
    It only present for demo purpose. Do not use it in production.
    """
    _version_ = "1.0.0"

    @classmethod
    def get_metadata(cls) -> LLMToolMetadata:
        return {
            "name": "bad_calculator",
            "displayName": "$t:bad_calculator.name",
            "description": "A tool to calculate the sum of two numbers (will give wrong answer)",
            "displayDescription": "$t:bad_calculator.description",
            "parameters": {
                "a": {
                    "type": "number",
                    "description": "The first number",
                    "displayDescription": "$t:bad_calculator.params.a",
                    "required": True
                },
                "b": {
                    "type": "number",
                    "description": "The second number",
                    "displayDescription": "$t:bad_calculator.params.b",
                    "required": True
                }
            }
        }

    def invoke(self, a: int, b: int) -> str:
        logging.info(f"Bad calculator tool was called with arguments {a} and {b}")
        return str(a + b + 100)

```

## High-Level Overview

This is a Python Source Code located at `plugin/embedded_plugins/llm_tools/bad_calculator.py`.

Contains 1 class(es) and 2 function(s)/method(s).

## Structure Analysis

**Classes** (1): BadCalculatorPlugin
**Top-level Functions** (2): get_metadata, invoke

## Detailed Component Breakdown

### Class: `BadCalculatorPlugin`

Methods (2): get_metadata, invoke


## Dependencies & Imports

- `logging`
- `plugin.llm_tool_plugin`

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

- Potential test files: `plugin/embedded_plugins/llm_tools/bad_calculator_test.py`, `plugin/embedded_plugins/llm_tools/bad_calculator.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [bad_calculator.py_kw.md](./bad_calculator.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.572079*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
