# File Documentation: ai_search.md

## File Metadata
- **Path**: `docs/guides/ai_search.md`
- **Type**: Markdown Documentation
- **Size**: 1,593 bytes (1.56 KB)
- **Lines**: 32
- **Words**: 239
- **Characters**: 1,593
- **Last Modified**: 2025-11-19T02:13:23.792577
- **Extension**: `.md`

## Original Source

```markdown
---
sidebar_position: 2
slug: /ai_search
---

# Search

Conduct an AI search.

---

An AI search is a single-turn AI conversation using a predefined retrieval strategy (a hybrid search of weighted keyword similarity and weighted vector similarity) and the system's default chat model. It does not involve advanced RAG strategies like knowledge graph, auto-keyword, or auto-question. The related chunks are listed below the chat model's response in descending order based on their similarity scores. 

![Create search app](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/create_search_app.jpg)

![Search view](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/search_view.jpg)

:::tip NOTE
When debugging your chat assistant, you can use AI search as a reference to verify your model settings and retrieval strategy.
:::

## Prerequisites

- Ensure that you have configured the system's default models on the **Model providers** page.
- Ensure that the intended datasets are properly configured and the intended documents have finished file parsing.

## Frequently asked questions

### Key difference between an AI search and an AI chat?

A chat is a multi-turn AI conversation where you can define your retrieval strategy (a weighted reranking score can be used to replace the weighted vector similarity in a hybrid search) and choose your chat model. In an AI chat, you can configure advanced RAG strategies, such as knowledge graphs, auto-keyword, and auto-question, for your specific case. Retrieved chunks are not displayed along with the answer.

```

## High-Level Overview

This is a Markdown Documentation located at `docs/guides/ai_search.md`.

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

- Potential test files: `docs/guides/ai_search.md`, `docs/guides/ai_search.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [ai_search.md_kw.md](./ai_search.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.274554*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
