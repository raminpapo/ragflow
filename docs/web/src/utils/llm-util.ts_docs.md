# File Documentation: llm-util.ts

## File Metadata
- **Path**: `web/src/utils/llm-util.ts`
- **Type**: TypeScript Source Code
- **Size**: 658 bytes (0.64 KB)
- **Lines**: 25
- **Words**: 73
- **Characters**: 658
- **Last Modified**: 2025-11-19T02:13:24.856589
- **Extension**: `.ts`

## Original Source

```typescript
import { IThirdOAIModel } from '@/interfaces/database/llm';

export const getLLMIconName = (fid: string, llm_name: string) => {
  if (fid === 'FastEmbed') {
    return llm_name.split('/').at(0) ?? '';
  }

  return fid;
};

export const getLlmNameAndFIdByLlmId = (llmId?: string) => {
  const [llmName, fId] = llmId?.split('@') || [];

  return { fId, llmName };
};

// The names of the large models returned by the interface are similar to "deepseek-r1___OpenAI-API"
export function getRealModelName(llmName: string) {
  return llmName.split('__').at(0) ?? '';
}

export function buildLlmUuid(llm: IThirdOAIModel) {
  return `${llm.llm_name}@${llm.fid}`;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/utils/llm-util.ts`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (4): getLLMIconName, getLlmNameAndFIdByLlmId, getRealModelName, buildLlmUuid
**Imports** (1): @/interfaces/database/llm

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/interfaces/database/llm`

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

- Potential test files: `web/src/utils/llm-util.ts`, `web/src/utils/llm-util.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [llm-util.ts_kw.md](./llm-util.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.466009*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
