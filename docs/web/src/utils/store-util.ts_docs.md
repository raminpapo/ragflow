# File Documentation: store-util.ts

## File Metadata
- **Path**: `web/src/utils/store-util.ts`
- **Type**: TypeScript Source Code
- **Size**: 337 bytes (0.33 KB)
- **Lines**: 15
- **Words**: 30
- **Characters**: 337
- **Last Modified**: 2025-11-19T02:13:24.857589
- **Extension**: `.ts`

## Original Source

```typescript
export const getOneNamespaceEffectsLoading = (
  namespace: string,
  effects: Record<string, boolean>,
  effectNames: Array<string>,
) => {
  return effectNames.some(
    (effectName) => effects[`${namespace}/${effectName}`],
  );
};

export const delay = (ms: number) =>
  new Promise((resolve) => {
    setTimeout(resolve, ms);
  });

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/utils/store-util.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): getOneNamespaceEffectsLoading, delay

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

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

- Potential test files: `web/src/utils/store-util.ts`, `web/src/utils/store-util.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [store-util.ts_kw.md](./store-util.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.479447*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
