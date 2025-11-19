# Documentation: hierarchical_merger.json

**Path**: `rag/flow/tests/dsl_examples/hierarchical_merger.json`  
**Lines**: 85  
**Size**: 2136 bytes  
**Type**: .json  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

JSON configuration file.

**Top-level keys** (2): components, path

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `rag/flow/tests/dsl_examples/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hierarchical_merger.json`, `hierarchical_merger_test.json`