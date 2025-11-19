# File Documentation: plugin_manager.py

## File Metadata
- **Path**: `plugin/plugin_manager.py`
- **Type**: Python Source Code
- **Size**: 1,348 bytes (1.32 KB)
- **Lines**: 46
- **Words**: 129
- **Characters**: 1,348
- **Last Modified**: 2025-11-19T02:13:23.830577
- **Extension**: `.py`

## Original Source

```python
import logging
import os
from pathlib import Path
import pluginlib

from .common import PLUGIN_TYPE_LLM_TOOLS

from .llm_tool_plugin import LLMToolPlugin


class PluginManager:
    _llm_tool_plugins: dict[str, LLMToolPlugin]

    def __init__(self) -> None:
        self._llm_tool_plugins = {}

    def load_plugins(self) -> None:
        loader = pluginlib.PluginLoader(
            paths=[str(Path(os.path.dirname(__file__), "embedded_plugins"))]
        )
        
        for type, plugins in loader.plugins.items():
            for name, plugin in plugins.items():
                logging.info(f"Loaded {type} plugin {name} version {plugin.version}")

                if type == PLUGIN_TYPE_LLM_TOOLS:
                    metadata = plugin.get_metadata()
                    self._llm_tool_plugins[metadata["name"]] = plugin

    def get_llm_tools(self) -> list[LLMToolPlugin]:
        return list(self._llm_tool_plugins.values())

    def get_llm_tool_by_name(self, name: str) -> LLMToolPlugin | None:
        return self._llm_tool_plugins.get(name)

    def get_llm_tools_by_names(self, tool_names: list[str]) -> list[LLMToolPlugin]:
        results = []

        for name in tool_names:
            plugin = self._llm_tool_plugins.get(name)

            if plugin is not None:
                results.append(plugin)

        return results

```

## High-Level Overview

This is a Python Source Code located at `plugin/plugin_manager.py`.

Contains 1 class(es) and 5 function(s)/method(s).

## Structure Analysis

**Classes** (1): PluginManager
**Top-level Functions** (5): __init__, load_plugins, get_llm_tools, get_llm_tool_by_name, get_llm_tools_by_names

## Detailed Component Breakdown

### Class: `PluginManager`

Methods (5): __init__, load_plugins, get_llm_tools, get_llm_tool_by_name, get_llm_tools_by_names


## Dependencies & Imports

- `LLMToolPlugin`
- `PLUGIN_TYPE_LLM_TOOLS`
- `logging`
- `os`
- `pathlib`
- `pluginlib`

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

- Potential test files: `plugin/plugin_manager_test.py`, `plugin/plugin_manager.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [plugin_manager.py_kw.md](./plugin_manager.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.575946*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
