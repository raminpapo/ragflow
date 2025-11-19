# File Documentation: utils.ts

## File Metadata
- **Path**: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/utils.ts`
- **Type**: TypeScript Source Code
- **Size**: 531 bytes (0.52 KB)
- **Lines**: 25
- **Words**: 53
- **Characters**: 531
- **Last Modified**: 2025-11-19T02:13:24.709587
- **Extension**: `.ts`

## Original Source

```typescript
export type FormListItem = {
  frequency: number;
  tag: string;
};

export function transformTagFeaturesArrayToObject(
  list: Array<FormListItem> = [],
) {
  return list.reduce<Record<string, number>>((pre, cur) => {
    pre[cur.tag] = cur.frequency;

    return pre;
  }, {});
}

export function transformTagFeaturesObjectToArray(
  object: Record<string, number> = {},
) {
  return Object.keys(object).reduce<Array<FormListItem>>((pre, key) => {
    pre.push({ frequency: object[key], tag: key });

    return pre;
  }, []);
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/utils.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): type, transformTagFeaturesArrayToObject, transformTagFeaturesObjectToArray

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

- Potential test files: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/utils.ts`, `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/utils.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [utils.ts_kw.md](./utils.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.054982*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
