# File Documentation: general_pdf_all.json

## File Metadata
- **Path**: `rag/flow/tests/dsl_examples/general_pdf_all.json`
- **Type**: JSON Data File
- **Size**: 3,676 bytes (3.59 KB)
- **Lines**: 140
- **Words**: 145
- **Characters**: 3,676
- **Last Modified**: 2025-11-19T02:13:23.840577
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
                "slides": {
                    "parse_method": "presentation",
                    "suffix": [
                        "pptx"
                    ],
                    "output_format": "json"
                },
                "markdown": {
                  "suffix": [
                    "md",
                    "markdown"
                  ],
                  "output_format": "json"
                },
                "text": {
                  "suffix": ["txt"],
                  "output_format": "json"
                },
                "image": {
                  "parse_method": "vlm",
                  "llm_id":"glm-4.5v",
                  "lang": "Chinese",
                  "suffix": [
                    "jpg",
                    "jpeg",
                    "png",
                    "gif"
                  ],
                  "output_format": "text"
                },
                "audio": {
                  "suffix": [
                    "da",
                    "wave",
                    "wav",
                    "mp3",
                    "aac",
                    "flac",
                    "ogg",
                    "aiff",
                    "au",
                    "midi",
                    "wma",
                    "realaudio",
                    "vqf",
                    "oggvorbis",
                    "ape"
                  ],
                  "lang": "Chinese",
                  "llm_id": "SenseVoiceSmall",
                  "output_format": "json"
                },
                "email": {
                  "suffix": [
                    "msg"
                  ],
                  "fields": [
                    "from",
                    "to",
                    "cc",
                    "bcc",
                    "date",
                    "subject",
                    "body",
                    "attachments"
                  ],
                  "output_format": "json"
                }
              }
          }
        },
        "downstream": ["Splitter:0"],
        "upstream": ["Begin"]
    },
    "Splitter:0": {
        "obj": {
            "component_name": "Splitter",
            "params": {
              "chunk_token_size": 512,
              "delimiters": ["\n"],
              "overlapped_percent": 0
            }
        },
        "downstream": ["Tokenizer:0"],
        "upstream": ["Parser:0"]
    },
    "Tokenizer:0": {
        "obj": {
            "component_name": "Tokenizer",
            "params": {
            }
        },
        "downstream": [],
        "upstream": ["Chunker:0"]
    }
  },
  "path": []
}


```

## High-Level Overview

This is a JSON Data File located at `rag/flow/tests/dsl_examples/general_pdf_all.json`.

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

- Potential test files: `rag/flow/tests/dsl_examples/general_pdf_all.json`, `rag/flow/tests/dsl_examples/general_pdf_all.json`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

1 keywords identified. See [general_pdf_all.json_kw.md](./general_pdf_all.json_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.686063*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
