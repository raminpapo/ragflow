# File Documentation: context.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/context.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,317 bytes (1.29 KB)
- **Lines**: 57
- **Words**: 99
- **Characters**: 1,317
- **Last Modified**: 2025-11-19T02:13:24.562586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/context.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useDropdownManager, DropdownProvider

## Detailed Component Breakdown

### Component/Function: `DropdownContext`

### Component/Function: `DropdownProvider`


## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `web/src/pages/agent/canvas/context.tsx`, `web/src/pages/agent/canvas/context.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [context.tsx_kw.md](./context.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.620784*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
