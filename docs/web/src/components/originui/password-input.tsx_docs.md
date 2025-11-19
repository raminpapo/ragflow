# Documentation: password-input.tsx

**Path**: `web/src/components/originui/password-input.tsx`  
**Lines**: 46  
**Size**: 1642 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import React, { useId, useState } from 'react';
import { Input, InputProps } from '../ui/input';
```

**Functions/Constants** (3): PasswordInput, id, toggleVisibility


## Detailed Component Walkthrough

### `PasswordInput`
**Type**: Function/Component
**Parameters**: `{ ...props }, ref`

### `toggleVisibility`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): react
**Relative Imports** (1): ../ui/input

**Related Files in `web/src/components/originui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_password-input.tsx`, `password-input_test.tsx`