# Documentation: title-input.tsx

**Path**: `web/src/pages/agent/form-sheet/title-input.tsx`  
**Lines**: 62  
**Size**: 1711 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Input } from '@/components/ui/input';
import { RAGFlowNodeType } from '@/interfaces/database/agent';
import { PenLine } from 'lucide-react';
import { useCallback, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { BeginId, Operator } from '../constant';
import { useHandleNodeNameChange } from '../hooks/use-change-node-name';
import { useIsMcp } from '../hooks/use-is-mcp';

type TitleInputProps = {
  node?: RAGFlowNodeType;
};

export function TitleInput({ node }: TitleInputProps) {
  const { t } = useTranslation();
  const { name, handleNameBlur, handleNameChange } = useHandleNodeNameChange({
    id: node?.id,
    data: node?.data,
  });

  const operatorName: Operator = node?.data.label as Operator;

  const isMcp = useIsMcp(operatorName);

  const [isEditingMode, setIsEditingMode] = useState(false);

  const switchIsEditingMode = useCallback(() => {
    setIsEditingMode((prev) => !prev);
  }, []);

  const handleBlur = useCallback(() => {
    handleNameBlur();
    setIsEditingMode(false);
  }, [handleNameBlur]);

  if (isMcp) {
    return <div className="flex-1 text-base">MCP Config</div>;
  }

  return (
    <div className="flex items-center gap-1 flex-1">
      {node?.id === BeginId ? (
        <span>{t(BeginId)}</span>
      ) : isEditingMode ? (
        <Input
          value={name}
          onBlur={handleBlur}
          onChange={handleNameChange}
        ></Input>
      ) : (
        <div className="flex items-center gap-2.5 text-base">
          {name}
          <PenLine
            onClick={switchIsEditingMode}
            className="size-3.5 text-text-secondary cursor-pointer"
          />
        </div>
      )}
    </div>
  );
}

```

## Overview

**Imports** (8 total):
```typescript
import { Input } from '@/components/ui/input';
import { RAGFlowNodeType } from '@/interfaces/database/agent';
import { PenLine } from 'lucide-react';
import { useCallback, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { BeginId, Operator } from '../constant';
import { useHandleNodeNameChange } from '../hooks/use-change-node-name';
import { useIsMcp } from '../hooks/use-is-mcp';
```

**Type Definitions** (1): TitleInputProps

**Functions/Constants** (5): TitleInput, operatorName, isMcp, switchIsEditingMode, handleBlur


## Detailed Component Walkthrough

### `TitleInput`
**Type**: Function/Component
**Parameters**: `{ node }: TitleInputProps`


## Dependencies and Relationships

**External Dependencies** (5): @/components/ui/input, @/interfaces/database/agent, lucide-react, react, react-i18next
**Relative Imports** (3): ../constant, ../hooks/use-change-node-name, ../hooks/use-is-mcp

**Related Files in `web/src/pages/agent/form-sheet/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_title-input.tsx`, `title-input_test.tsx`