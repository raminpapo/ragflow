# Documentation: llm-label.tsx

**Path**: `web/src/components/llm-select/llm-label.tsx`  
**Lines**: 29  
**Size**: 687 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { getLLMIconName, getLlmNameAndFIdByLlmId } from '@/utils/llm-util';
import { memo } from 'react';
import { LlmIcon } from '../svg-icon';

interface IProps {
  id?: string;
  value?: string;
  onChange?: (value: string) => void;
  disabled?: boolean;
}

const LLMLabel = ({ value }: IProps) => {
  const { llmName, fId } = getLlmNameAndFIdByLlmId(value);

  return (
    <div className="flex items-center gap-1 text-xs text-text-secondary">
      <LlmIcon
        name={getLLMIconName(fId, llmName)}
        width={20}
        height={20}
        size={'small'}
      />
      <span className="flex-1 truncate"> {llmName}</span>
    </div>
  );
};

export default memo(LLMLabel);

```

## Overview

**Imports** (3 total):
```typescript
import { getLLMIconName, getLlmNameAndFIdByLlmId } from '@/utils/llm-util';
import { memo } from 'react';
import { LlmIcon } from '../svg-icon';
```

**Interfaces** (1): IProps

**Functions/Constants** (1): LLMLabel


## Detailed Component Walkthrough

### `LLMLabel`
**Type**: Function/Component
**Parameters**: `{ value }: IProps`


## Dependencies and Relationships

**External Dependencies** (2): @/utils/llm-util, react
**Relative Imports** (1): ../svg-icon

**Related Files in `web/src/components/llm-select/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_llm-label.tsx`, `llm-label_test.tsx`