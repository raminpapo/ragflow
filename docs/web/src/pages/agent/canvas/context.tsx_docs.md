# Documentation: context.tsx

**Path**: `web/src/pages/agent/canvas/context.tsx`  
**Lines**: 57  
**Size**: 1317 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import {
  createContext,
  ReactNode,
  useCallback,
  useContext,
  useRef,
} from 'react';

interface DropdownContextType {
  canShowDropdown: () => boolean;
  setActiveDropdown: (type: 'handle' | 'drag') => void;
  clearActiveDropdown: () => void;
}

const DropdownContext = createContext<DropdownContextType | null>(null);

export const useDropdownManager = () => {
  const context = useContext(DropdownContext);
  if (!context) {
    throw new Error('useDropdownManager must be used within DropdownProvider');
  }
  return context;
};

interface DropdownProviderProps {
  children: ReactNode;
}

export const DropdownProvider = ({ children }: DropdownProviderProps) => {
  const activeDropdownRef = useRef<'handle' | 'drag' | null>(null);

  const canShowDropdown = useCallback(() => {
    const current = activeDropdownRef.current;
    return !current;
  }, []);

  const setActiveDropdown = useCallback((type: 'handle' | 'drag') => {
    activeDropdownRef.current = type;
  }, []);

  const clearActiveDropdown = useCallback(() => {
    activeDropdownRef.current = null;
  }, []);

  const value: DropdownContextType = {
    canShowDropdown,
    setActiveDropdown,
    clearActiveDropdown,
  };

  return (
    <DropdownContext.Provider value={value}>
      {children}
    </DropdownContext.Provider>
  );
};

```

## Overview

**Imports** (1 total):
```typescript
import {
```

**Interfaces** (2): DropdownContextType, DropdownProviderProps

**Functions/Constants** (10): DropdownContext, useDropdownManager, context, DropdownProvider, activeDropdownRef, canShowDropdown, current, setActiveDropdown, clearActiveDropdown, value


## Detailed Component Walkthrough

### `useDropdownManager`
**Type**: Function/Component

### `DropdownProvider`
**Type**: Function/Component
**Parameters**: `{ children }: DropdownProviderProps`


## Dependencies and Relationships


**Related Files in `web/src/pages/agent/canvas/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_context.tsx`, `context_test.tsx`