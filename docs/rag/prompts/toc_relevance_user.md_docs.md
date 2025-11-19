# Documentation: toc_relevance_user.md

**Path**: `rag/prompts/toc_relevance_user.md`  
**Lines**: 18  
**Size**: 405 bytes  
**Type**: .md  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```md
# User Prompt: TOC Relevance Evaluation

You will now receive:
1. A JSON list of TOC items (each with `level` and `title`)
2. A user query string.

Traverse the TOC hierarchically based on level numbers and assign scores (5,3,1,0,-1) according to the rules in the system prompt.  
Output **only** the JSON array with the added `"score"` field.

---

**Input TOC:**
{{ toc_json }}

**Query:**
{{ query }}


```

## Overview

Markdown documentation with 1 sections:
- User Prompt: TOC Relevance Evaluation

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `rag/prompts/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_toc_relevance_user.md`, `toc_relevance_user_test.md`