# File Documentation: title-input.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form-sheet/title-input.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,711 bytes (1.67 KB)
- **Lines**: 62
- **Words**: 163
- **Characters**: 1,711
- **Last Modified**: 2025-11-19T02:13:24.584586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form-sheet/title-input.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): TitleInput
**Imports** (8): @/components/ui/input, @/interfaces/database/agent, lucide-react, react, react-i18next, ../constant, ../hooks/use-change-node-name, ../hooks/use-is-mcp

## Detailed Component Breakdown

### Component/Function: `TitleInput`


## Dependencies & Imports

- `../constant`
- `../hooks/use-change-node-name`
- `../hooks/use-is-mcp`
- `@/components/ui/input`
- `@/interfaces/database/agent`
- `lucide-react`
- `react-i18next`
- `react`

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

- Potential test files: `web/src/pages/agent/form-sheet/title-input.tsx`, `web/src/pages/agent/form-sheet/title-input.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [title-input.tsx_kw.md](./title-input.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.861081*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
