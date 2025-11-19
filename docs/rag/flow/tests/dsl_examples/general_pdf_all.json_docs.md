# Documentation: general_pdf_all.json

**Path**: `rag/flow/tests/dsl_examples/general_pdf_all.json`  
**Lines**: 140  
**Size**: 3676 bytes  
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

**Test files**: Look for `test_general_pdf_all.json`, `general_pdf_all_test.json`