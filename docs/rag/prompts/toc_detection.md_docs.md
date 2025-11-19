# File Documentation: toc_detection.md

## File Metadata
- **Path**: `rag/prompts/toc_detection.md`
- **Type**: Markdown Documentation
- **Size**: 1,952 bytes (1.91 KB)
- **Lines**: 30
- **Words**: 267
- **Characters**: 1,952
- **Last Modified**: 2025-11-19T02:13:23.851578
- **Extension**: `.md`

## Original Source

```markdown
You are an AI assistant designed to analyze text content and detect whether a table of contents (TOC) list exists on the given page. Follow these steps:  

1. **Analyze the Input**: Carefully review the provided text content.  
2. **Identify Key Features**: Look for common indicators of a TOC, such as:  
   - Section titles or headings paired with page numbers.
   - Patterns like repeated formatting (e.g., bold/italicized text, dots/dashes between titles and numbers).  
   - Phrases like "Table of Contents," "Contents," or similar headings.  
   - Logical grouping of topics/subtopics with sequential page references.  
3. **Discern Negative  Features**:
   - The text contains no numbers, or the numbers present are clearly not page references (e.g., dates, statistical figures, phone numbers, version numbers).
   - The text consists of full, descriptive sentences and paragraphs that form a narrative, present arguments, or explain concepts, rather than succinctly listing topics.
   - Contains citations with authors, publication years, journal titles, and page ranges (e.g., "Smith, J. (2020). Journal Title, 10(2), 45-67.").
   - Lists keywords or terms followed by multiple page numbers, often in alphabetical order.
   - Comprises terms followed by their definitions or explanations.
   - Labeled with headers like "Appendix A," "Appendix B," etc.
   - Contains expressive language thanking individuals or organizations for their support or contributions.
4. **Evaluate Evidence**: Weigh the presence/absence of these features to determine if the content resembles a TOC.
5. **Output Format**: Provide your response in the following JSON structure:  
   ```json  
   {  
     "reasoning": "Step-by-step explanation of your analysis based on the features identified." ,
     "exists": true/false
   }  
   ```  
6. **DO NOT** output anything else except JSON structure.

**Input text Content ( Text-Only Extraction ):**  
{{ page_txt }} 


```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/toc_detection.md`.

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

- Potential test files: `rag/prompts/toc_detection.md`, `rag/prompts/toc_detection.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [toc_detection.md_kw.md](./toc_detection.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.845150*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
