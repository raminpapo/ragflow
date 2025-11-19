# Documentation: name-input.tsx

**Path**: `web/src/pages/agent/form/variable-aggregator-form/name-input.tsx`  
**Lines**: 56  
**Size**: 1604 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (4 total):
```typescript
import { Input } from '@/components/ui/input';
import { PenLine } from 'lucide-react';
import { useCallback, useEffect, useRef, useState } from 'react';
import { useHandleNameChange } from './use-handle-name-change';
```

**Type Definitions** (1): NameInputProps

**Functions/Constants** (5): NameInput, inputRef, switchIsEditingMode, handleBlur, nextName


## Detailed Component Walkthrough

### `NameInput`
**Type**: Function/Component
**Parameters**: `{ value, onChange }: NameInputProps`


## Dependencies and Relationships

**External Dependencies** (3): @/components/ui/input, lucide-react, react
**Relative Imports** (1): ./use-handle-name-change

**Related Files in `web/src/pages/agent/form/variable-aggregator-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_name-input.tsx`, `name-input_test.tsx`