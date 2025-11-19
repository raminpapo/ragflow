# File Documentation: autokeyword_autoquestion.mdx

## File Metadata
- **Path**: `docs/guides/dataset/autokeyword_autoquestion.mdx`
- **Type**: Text File (.mdx)
- **Size**: 4,888 bytes (4.77 KB)
- **Lines**: 73
- **Words**: 598
- **Characters**: 4,854
- **Last Modified**: 2025-11-19T02:13:23.794577
- **Extension**: `.mdx`

## Original Source

```
---
sidebar_position: 3
slug: /autokeyword_autoquestion
---

# Auto-keyword Auto-question
import APITable from '@site/src/components/APITable';

Use a chat model to generate keywords or questions from each chunk in the dataset.

---

When selecting a chunking method, you can also enable auto-keyword or auto-question generation to increase retrieval rates. This feature uses a chat model to produce a specified number of keywords and questions from each created chunk, generating an "additional layer of information" from the original content.

:::caution WARNING
Enabling this feature increases document indexing time and uses extra tokens, as all created chunks will be sent to the chat model for keyword or question generation.
:::

## What is Auto-keyword?

Auto-keyword refers to the auto-keyword generation feature of RAGFlow. It uses a chat model to generate a set of keywords or synonyms from each chunk to correct errors and enhance retrieval accuracy. This feature is implemented as a slider under **Page rank** on the **Configuration** page of your dataset.

**Values**:  

- 0: (Default) Disabled.  
- Between 3 and 5 (inclusive): Recommended if you have chunks of approximately 1,000 characters. 
- 30 (maximum) 

:::tip NOTE
- If your chunk size increases, you can increase the value accordingly. Please note, as the value increases, the marginal benefit decreases. 
- An Auto-keyword value must be an integer. If you set it to a non-integer, say 1.7, it will be rounded down to the nearest integer, which in this case is 1.
:::

## What is Auto-question?

Auto-question is a feature of RAGFlow that automatically generates questions from chunks of data using a chat model. These questions (e.g. who, what, and why) also help correct errors and improve the matching of user queries. The feature usually works with FAQ retrieval scenarios involving product manuals or policy documents. And you can find this feature as a slider under **Page rank** on the **Configuration** page of your dataset.

**Values**:

- 0: (Default) Disabled.  
- 1 or 2: Recommended if you have chunks of approximately 1,000 characters.  
- 10 (maximum)

:::tip NOTE
- If your chunk size increases, you can increase the value accordingly. Please note, as the value increases, the marginal benefit decreases. 
- An Auto-question value must be an integer. If you set it to a non-integer, say 1.7, it will be rounded down to the nearest integer, which in this case is 1.
:::

## Tips from the community

The Auto-keyword or Auto-question values relate closely to the chunking size in your dataset. However, if you are new to this feature and unsure which value(s) to start with, the following are some value settings we gathered from our community. While they may not be accurate, they provide a starting point at the very least.

```mdx-code-block
<APITable>
```

| Use cases or typical scenarios                                      | Document volume/length          | Auto_keyword (0–30)        | Auto_question (0–10)       |
|---------------------------------------------------------------------|---------------------------------|----------------------------|----------------------------|
| Internal process guidance for employee handbook                     | Small, under 10 pages           | 0                          | 0                          |
| Customer service FAQs                                               | Medium, 10–100 pages            | 3–7                        | 1–3                        |
| Technical white papers: Development standards, protocol details     | Large, over 100 pages           | 2–4                        | 1–2                        |
| Contracts / Regulations / Legal clause retrieval                    | Large, over 50 pages            | 2–5                        | 0–1                        |
| Multi-repository layered new documents + old archive                | Many                            | Adjust as appropriate      |Adjust as appropriate       |
| Social media comment pool: multilingual & mixed spelling            | Very large volume of short text | 8–12                       | 0                          |
| Operational logs for troubleshooting                                | Very large volume of short text | 3–6                        | 0                          |
| Marketing asset library: multilingual product descriptions          | Medium                          | 6–10                       | 1–2                        |
| Training courses / eBooks                                           | Large                           | 2–5                        | 1–2                        |
| Maintenance manual: equipment diagrams + steps                      | Medium                          | 3–7                        | 1–2                        |

```mdx-code-block
</APITable>
```

```

## High-Level Overview

This is a Text File (.mdx) located at `docs/guides/dataset/autokeyword_autoquestion.mdx`.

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

- Potential test files: `docs/guides/dataset/autokeyword_autoquestion.mdx`, `docs/guides/dataset/autokeyword_autoquestion.mdx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [autokeyword_autoquestion.mdx_kw.md](./autokeyword_autoquestion.mdx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.294880*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
