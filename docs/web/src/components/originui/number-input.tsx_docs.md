# Documentation: number-input.tsx

**Path**: `web/src/components/originui/number-input.tsx`  
**Lines**: 93  
**Size**: 2241 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { MinusIcon, PlusIcon } from 'lucide-react';
import React, { useEffect, useMemo, useState } from 'react';

interface NumberInputProps {
  className?: string;
  value?: number;
  onChange?: (value: number) => void;
  height?: number | string;
}

const NumberInput: React.FC<NumberInputProps> = ({
  className,
  value: initialValue,
  onChange,
  height,
}) => {
  const [value, setValue] = useState<number>(() => {
    return initialValue ?? 0;
  });

  useEffect(() => {
    if (initialValue !== undefined) {
      setValue(initialValue);
    }
  }, [initialValue]);

  const handleDecrement = () => {
    if (value > 0) {
      setValue(value - 1);
      onChange?.(value - 1);
    }
  };

  const handleIncrement = () => {
    setValue(value + 1);
    onChange?.(value + 1);
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const newValue = Number(e.target.value);
    if (!isNaN(newValue)) {
      setValue(newValue);
      onChange?.(newValue);
    }
  };

  const handleInput = (e: React.ChangeEvent<HTMLInputElement>) => {
    // If the input value is not a number, the input is not allowed
    if (!/^\d*$/.test(e.target.value)) {
      e.preventDefault();
    }
  };
  const style = useMemo(
    () => ({
      height: height ? `${height.toString().replace('px', '')}px` : 'auto',
    }),
    [height],
  );
  return (
    <div
      className={`flex h-10 items-center space-x-2 border-[1px] rounded-lg w-[150px] ${className || ''}`}
      style={style}
    >
      <button
        type="button"
        className="w-10 p-2 focus:outline-none border-r-[1px]"
        onClick={handleDecrement}
        style={style}
      >
        <MinusIcon size={16} aria-hidden="true" />
      </button>
      <input
        type="text"
        value={value}
        onInput={handleInput}
        onChange={handleChange}
        className="w-full flex-1 text-center bg-transparent focus:outline-none"
        style={style}
      />
      <button
        type="button"
        className="w-10 p-2 focus:outline-none border-l-[1px]"
        onClick={handleIncrement}
        style={style}
      >
        <PlusIcon size={16} aria-hidden="true" />
      </button>
    </div>
  );
};

export default NumberInput;

```

## Overview

**Imports** (2 total):
```typescript
import { MinusIcon, PlusIcon } from 'lucide-react';
import React, { useEffect, useMemo, useState } from 'react';
```

**Interfaces** (1): NumberInputProps

**React Components** (1): NumberInput

**Functions/Constants** (7): NumberInput, handleDecrement, handleIncrement, handleChange, newValue, handleInput, style


## Detailed Component Walkthrough

### `handleDecrement`
**Type**: Function/Component

### `handleIncrement`
**Type**: Function/Component

### `handleChange`
**Type**: Function/Component
**Parameters**: `e: React.ChangeEvent<HTMLInputElement>`

### `handleInput`
**Type**: Function/Component
**Parameters**: `e: React.ChangeEvent<HTMLInputElement>`


## Dependencies and Relationships

**External Dependencies** (2): lucide-react, react

**Related Files in `web/src/components/originui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_number-input.tsx`, `number-input_test.tsx`