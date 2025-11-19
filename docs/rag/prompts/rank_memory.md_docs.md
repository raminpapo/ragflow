# File Documentation: rank_memory.md

## File Metadata
- **Path**: `rag/prompts/rank_memory.md`
- **Type**: Markdown Documentation
- **Size**: 857 bytes (0.84 KB)
- **Lines**: 30
- **Words**: 124
- **Characters**: 842
- **Last Modified**: 2025-11-19T02:13:23.850578
- **Extension**: `.md`

## Original Source

```markdown
**Task**: Sort the tool call results based on relevance to the overall goal and current sub-goal. Return ONLY a sorted list of indices (0-indexed).

**Rules**:
1. Analyze each result's contribution to both:
   - The overall goal (primary priority)
   - The current sub-goal (secondary priority)
2. Sort from MOST relevant (highest impact) to LEAST relevant
3. Output format: Strictly a Python-style list of integers. Example: [2, 0, 1]

🔹 Overall Goal: {{ goal }}
🔹 Sub-goal: {{ sub_goal }}

**Examples**:  
🔹 Tool Response:  
 - index: 0
     > Tokyo temperature is 78°F.
 - index: 1
     > Error: Authentication failed (expired API key).
 - index: 2
     > Available: 12 widgets in stock (max 5 per customer).
 
 → rank: [1,2,0]<|stop|>
 

**Your Turn**:  
🔹 Tool Response:
{% for f in results %}
 - index: f.i
     > f.content
{% endfor %}
```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/rank_memory.md`.

## Structure Analysis

Structure analysis not available for this file type.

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

- Potential test files: `rag/prompts/rank_memory.md`, `rag/prompts/rank_memory.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [rank_memory.md_kw.md](./rank_memory.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.833260*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
