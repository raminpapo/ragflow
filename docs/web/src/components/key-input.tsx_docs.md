# Documentation: key-input.tsx

**Path**: `web/src/components/key-input.tsx`  
**Lines**: 24  
**Size**: 769 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Input, InputProps } from '@/components/ui/input';
import { ChangeEvent, forwardRef, useCallback } from 'react';

type KeyInputProps = {
  value?: string;
  onChange?: (value: string) => void;
  searchValue?: string | RegExp;
} & Omit<InputProps, 'onChange'>;

export const KeyInput = forwardRef<HTMLInputElement, KeyInputProps>(
  function KeyInput({ value, onChange, searchValue = /[^a-zA-Z0-9_]/g }, ref) {
    const handleChange = useCallback(
      (e: ChangeEvent<HTMLInputElement>) => {
        const value = e.target.value ?? '';
        const filteredValue = value.replace(searchValue, '');
        onChange?.(filteredValue);
      },
      [onChange, searchValue],
    );

    return <Input value={value} onChange={handleChange} ref={ref} />;
  },
);

```

## Overview

**Imports** (2 total):
```typescript
import { Input, InputProps } from '@/components/ui/input';
import { ChangeEvent, forwardRef, useCallback } from 'react';
```

**Type Definitions** (1): KeyInputProps

**Functions/Constants** (5): KeyInput, KeyInput, handleChange, value, filteredValue


## Detailed Component Walkthrough

### `KeyInput`
**Type**: Function/Component
**Parameters**: `{ value, onChange, searchValue = /[^a-zA-Z0-9_]/g }, ref`


## Dependencies and Relationships

**External Dependencies** (2): @/components/ui/input, react

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_key-input.tsx`, `key-input_test.tsx`