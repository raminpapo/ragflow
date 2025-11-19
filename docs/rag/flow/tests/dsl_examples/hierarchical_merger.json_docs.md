# File Documentation: hierarchical_merger.json

## File Metadata
- **Path**: `rag/flow/tests/dsl_examples/hierarchical_merger.json`
- **Type**: JSON Data File
- **Size**: 2,136 bytes (2.09 KB)
- **Lines**: 85
- **Words**: 89
- **Characters**: 2,136
- **Last Modified**: 2025-11-19T02:13:23.841578
- **Extension**: `.json`

## Original Source

```json
{
  "components": {
    "File": {
        "obj":{
            "component_name": "File",
            "params": {
            }
        },
        "downstream": ["Parser:0"],
        "upstream": []
    },
    "Parser:0": {
        "obj": {
            "component_name": "Parser",
            "params": {
              "setups": {
                "pdf": {
                  "parse_method": "deepdoc",
                  "vlm_name": "",
                  "lang": "Chinese",
                  "suffix": [
                    "pdf"
                  ],
                  "output_format": "json"
                },
                "spreadsheet": {
                  "suffix": [
                    "xls",
                    "xlsx",
                    "csv"
                  ],
                  "output_format": "html"
                },
                "word": {
                  "suffix": [
                    "doc",
                    "docx"
                  ],
                  "output_format": "json"
                },
                "markdown": {
                  "suffix": [
                    "md",
                    "markdown"
                  ],
                  "output_format": "text"
                },
                "text": {
                  "suffix": ["txt"],
                  "output_format": "json"
                }
              }
          }
        },
        "downstream": ["Splitter:0"],
        "upstream": ["File"]
    },
    "Splitter:0": {
        "obj": {
            "component_name": "Splitter",
            "params": {
              "chunk_token_size": 512,
              "delimiters": ["\r\n"],
              "overlapped_percent": 0
            }
        },
        "downstream": ["HierarchicalMerger:0"],
        "upstream": ["Parser:0"]
    },
    "HierarchicalMerger:0": {
        "obj": {
            "component_name": "HierarchicalMerger",
            "params": {
              "levels": [["^#[^#]"], ["^##[^#]"], ["^###[^#]"], ["^####[^#]"]],
              "hierarchy": 2
            }
        },
        "downstream": [],
        "upstream": ["Splitter:0"]
    }
  },
  "path": []
}


```

## High-Level Overview

This is a JSON Data File located at `rag/flow/tests/dsl_examples/hierarchical_merger.json`.

## Structure Analysis

**Configuration File**: Contains structured data/configuration.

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

- Potential test files: `rag/flow/tests/dsl_examples/hierarchical_merger.json`, `rag/flow/tests/dsl_examples/hierarchical_merger.json`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

1 keywords identified. See [hierarchical_merger.json_kw.md](./hierarchical_merger.json_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.687941*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
