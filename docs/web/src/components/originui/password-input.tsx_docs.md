# File Documentation: password-input.tsx

## File Metadata
- **Path**: `web/src/components/originui/password-input.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,642 bytes (1.60 KB)
- **Lines**: 46
- **Words**: 171
- **Characters**: 1,642
- **Last Modified**: 2025-11-19T02:13:24.451584
- **Extension**: `.tsx`

## Original Source

```tsx
// https://originui.com/r/comp-23.json

'use client';

import React, { useId, useState } from 'react';
import { Input, InputProps } from '../ui/input';

export default React.forwardRef<HTMLInputElement, InputProps>(
  function PasswordInput({ ...props }, ref) {
    const id = useId();
    const [isVisible, setIsVisible] = useState<boolean>(false);

    const toggleVisibility = () => setIsVisible((prevState) => !prevState);

    return (
      <div className="*:not-first:mt-2">
        {/* <Label htmlFor={id}>Show/hide password input</Label> */}
        <div className="relative">
          <Input
            id={id}
            className="pe-9"
            placeholder="Password"
            type={isVisible ? 'text' : 'password'}
            ref={ref}
            {...props}
          />
          <button
            className="text-muted-foreground/80 hover:text-foreground focus-visible:border-ring focus-visible:ring-ring/50 absolute inset-y-0 end-0 flex h-full w-9 items-center justify-center rounded-e-md transition-[color,box-shadow] outline-none focus:z-10 focus-visible:ring-[3px] disabled:pointer-events-none disabled:cursor-not-allowed disabled:opacity-50"
            type="button"
            onClick={toggleVisibility}
            aria-label={isVisible ? 'Hide password' : 'Show password'}
            aria-pressed={isVisible}
            aria-controls="password"
          >
            {/* {isVisible ? (
              <EyeOffIcon size={16} aria-hidden="true" />
            ) : (
              <EyeIcon size={16} aria-hidden="true" />
            )} */}
          </button>
        </div>
      </div>
    );
  },
);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/originui/password-input.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): React
**Imports** (2): react, ../ui/input

## Detailed Component Breakdown

### Component/Function: `PasswordInput`


## Dependencies & Imports

- `../ui/input`
- `react`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Potential test files: `web/src/components/originui/password-input.tsx`, `web/src/components/originui/password-input.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [password-input.tsx_kw.md](./password-input.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.385198*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
