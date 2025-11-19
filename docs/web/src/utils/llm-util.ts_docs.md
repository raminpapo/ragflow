# Documentation: llm-util.ts

**Path**: `web/src/utils/llm-util.ts`  
**Lines**: 25  
**Size**: 658 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (1 total):
```typescript
import { IThirdOAIModel } from '@/interfaces/database/llm';
```

**Interfaces** (1): are

**Functions/Constants** (4): getLLMIconName, getLlmNameAndFIdByLlmId, getRealModelName, buildLlmUuid


## Detailed Component Walkthrough

### `getLLMIconName`
**Type**: Function/Component
**Parameters**: `fid: string, llm_name: string`

### `getLlmNameAndFIdByLlmId`
**Type**: Function/Component
**Parameters**: `llmId?: string`

### `getRealModelName`
**Type**: Function/Component
**Parameters**: `llmName: string`

### `buildLlmUuid`
**Type**: Function/Component
**Parameters**: `llm: IThirdOAIModel`


## Dependencies and Relationships

**External Dependencies** (1): @/interfaces/database/llm

**Related Files in `web/src/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_llm-util.ts`, `llm-util_test.ts`