# File Documentation: name-input.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/variable-aggregator-form/name-input.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,604 bytes (1.57 KB)
- **Lines**: 56
- **Words**: 142
- **Characters**: 1,604
- **Last Modified**: 2025-11-19T02:13:24.652586
- **Extension**: `.tsx`

## Original Source

```tsx
import { Input } from '@/components/ui/input';
import { PenLine } from 'lucide-react';
import { useCallback, useEffect, useRef, useState } from 'react';
import { useHandleNameChange } from './use-handle-name-change';

type NameInputProps = {
  value: string;
  onChange: (value: string) => void;
};

export function NameInput({ value, onChange }: NameInputProps) {
  const { name, handleNameBlur, handleNameChange } = useHandleNameChange(value);
  const inputRef = useRef<HTMLInputElement>(null);

  const [isEditingMode, setIsEditingMode] = useState(false);

  const switchIsEditingMode = useCallback(() => {
    setIsEditingMode((prev) => !prev);
  }, []);

  const handleBlur = useCallback(() => {
    const nextName = handleNameBlur();
    setIsEditingMode(false);
    onChange(nextName);
  }, [handleNameBlur, onChange]);

  useEffect(() => {
    if (isEditingMode && inputRef.current) {
      requestAnimationFrame(() => {
        inputRef.current?.focus();
      });
    }
  }, [isEditingMode]);

  return (
    <div className="flex items-center gap-1 flex-1">
      {isEditingMode ? (
        <Input
          ref={inputRef}
          value={name}
          onBlur={handleBlur}
          onChange={handleNameChange}
        ></Input>
      ) : (
        <div className="flex items-center justify-between gap-2 text-base w-full">
          <span className="truncate flex-1">{name}</span>
          <PenLine
            onClick={switchIsEditingMode}
            className="size-3.5 text-text-secondary cursor-pointer hidden group-hover:block"
          />
        </div>
      )}
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/variable-aggregator-form/name-input.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): NameInput
**Imports** (4): @/components/ui/input, lucide-react, react, ./use-handle-name-change

## Detailed Component Breakdown

### Component/Function: `NameInput`


## Dependencies & Imports

- `./use-handle-name-change`
- `@/components/ui/input`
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

- Potential test files: `web/src/pages/agent/form/variable-aggregator-form/name-input.tsx`, `web/src/pages/agent/form/variable-aggregator-form/name-input.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [name-input.tsx_kw.md](./name-input.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.434389*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
