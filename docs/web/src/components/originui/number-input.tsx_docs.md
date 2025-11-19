# File Documentation: number-input.tsx

## File Metadata
- **Path**: `web/src/components/originui/number-input.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,241 bytes (2.19 KB)
- **Lines**: 93
- **Words**: 225
- **Characters**: 2,241
- **Last Modified**: 2025-11-19T02:13:24.451584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/originui/number-input.tsx`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (1): NumberInput
**Imports** (2): lucide-react, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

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

- Potential test files: `web/src/components/originui/number-input.tsx`, `web/src/components/originui/number-input.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [number-input.tsx_kw.md](./number-input.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.382406*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
