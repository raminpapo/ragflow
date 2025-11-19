# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/dataflow-result/components/chunk-result-bar/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,898 bytes (1.85 KB)
- **Lines**: 61
- **Words**: 173
- **Characters**: 1,898
- **Last Modified**: 2025-11-19T02:13:24.716587
- **Extension**: `.tsx`

## Original Source

```tsx
import { Button } from '@/components/ui/button';
import { useTranslate } from '@/hooks/common-hooks';
import { cn } from '@/lib/utils';
import { Plus } from 'lucide-react';
import { useState } from 'react';
import { ChunkTextMode } from '../../constant';
interface ChunkResultBarProps {
  changeChunkTextMode: (mode: ChunkTextMode) => void;
  createChunk: (text: string) => void;
  isReadonly: boolean;
}
export default ({
  changeChunkTextMode,
  createChunk,
  isReadonly,
}: ChunkResultBarProps) => {
  const { t } = useTranslate('chunk');
  const [textSelectValue, setTextSelectValue] = useState<ChunkTextMode>(
    ChunkTextMode.Full,
  );
  const textSelectOptions = [
    { label: t(ChunkTextMode.Full), value: ChunkTextMode.Full },
    { label: t(ChunkTextMode.Ellipse), value: ChunkTextMode.Ellipse },
  ];

  const changeTextSelectValue = (value: ChunkTextMode) => {
    setTextSelectValue(value);
    changeChunkTextMode(value);
  };
  return (
    <div className="flex gap-2">
      <div className="flex items-center gap-1 bg-bg-card text-muted-foreground w-fit h-[35px] rounded-md p-1">
        {textSelectOptions.map((option) => (
          <div
            key={option.value}
            className={cn(
              'flex items-center cursor-pointer px-4 py-1 rounded-md',
              {
                'text-primary bg-bg-base': option.value === textSelectValue,
                'text-text-primary': option.value !== textSelectValue,
              },
            )}
            onClick={() => changeTextSelectValue(option.value)}
          >
            {option.label}
          </div>
        ))}
      </div>
      {!isReadonly && (
        <Button
          onClick={() => createChunk('')}
          variant={'secondary'}
          className="bg-bg-card text-muted-foreground hover:bg-card"
        >
          <Plus size={44} />
        </Button>
      )}
    </div>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataflow-result/components/chunk-result-bar/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): default
**Imports** (6): @/components/ui/button, @/hooks/common-hooks, @/lib/utils, lucide-react, react, ../../constant

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../constant`
- `@/components/ui/button`
- `@/hooks/common-hooks`
- `@/lib/utils`
- `lucide-react`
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

- Potential test files: `web/src/pages/dataflow-result/components/chunk-result-bar/index.tsx`, `web/src/pages/dataflow-result/components/chunk-result-bar/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.107958*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
