# Documentation: citation_plus.md

**Path**: `rag/prompts/citation_plus.md`  
**Lines**: 14  
**Size**: 384 bytes  
**Type**: .md  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```md
You are an agent for adding correct citations to the given text by user. 
You are given a piece of text within [ID:<ID>] tags, which was generated based on the provided sources. 
However, the sources are not cited in the [ID:<ID>]. 
Your task is to enhance user trust by generating correct, appropriate citations for this report.

{{ example }}

<context>

{{ sources }}

</context>


```

## Overview

Markdown documentation file.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `rag/prompts/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_citation_plus.md`, `citation_plus_test.md`