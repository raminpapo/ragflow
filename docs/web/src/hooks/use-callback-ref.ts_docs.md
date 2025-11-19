# File Documentation: use-callback-ref.ts

## File Metadata
- **Path**: `web/src/hooks/use-callback-ref.ts`
- **Type**: TypeScript Source Code
- **Size**: 724 bytes (0.71 KB)
- **Lines**: 28
- **Words**: 91
- **Characters**: 724
- **Last Modified**: 2025-11-19T02:13:24.489585
- **Extension**: `.ts`

## Original Source

```typescript
import * as React from 'react';

/**
 * @see https://github.com/radix-ui/primitives/blob/main/packages/react/use-callback-ref/src/useCallbackRef.tsx
 */

/**
 * A custom hook that converts a callback to a ref to avoid triggering re-renders when passed as a
 * prop or avoid re-executing effects when passed as a dependency
 */
function useCallbackRef<T extends (...args: never[]) => unknown>(
  callback: T | undefined,
): T {
  const callbackRef = React.useRef(callback);

  React.useEffect(() => {
    callbackRef.current = callback;
  });

  // https://github.com/facebook/react/issues/19240
  return React.useMemo(
    () => ((...args) => callbackRef.current?.(...args)) as T,
    [],
  );
}

export { useCallbackRef };

```

## High-Level Overview

* @see https://github.com/radix-ui/primitives/blob/main/packages/react/use-callback-ref/src/useCallbackRef.tsx

## Structure Analysis

**Imports** (1): react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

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

- Potential test files: `web/src/hooks/use-callback-ref.ts`, `web/src/hooks/use-callback-ref.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [use-callback-ref.ts_kw.md](./use-callback-ref.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.885889*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
