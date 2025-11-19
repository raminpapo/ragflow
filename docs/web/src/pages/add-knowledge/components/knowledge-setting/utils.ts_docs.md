# File Documentation: utils.ts

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/utils.ts`
- **Type**: TypeScript Source Code
- **Size**: 656 bytes (0.64 KB)
- **Lines**: 21
- **Words**: 76
- **Characters**: 656
- **Last Modified**: 2025-11-19T02:13:24.546585
- **Extension**: `.ts`

## Original Source

```typescript
const getImageName = (prefix: string, length: number) =>
  new Array(length)
    .fill(0)
    .map((x, idx) => `chunk-method/${prefix}-0${idx + 1}`);

export const ImageMap = {
  book: getImageName('book', 4),
  laws: getImageName('law', 2),
  manual: getImageName('manual', 4),
  picture: getImageName('media', 2),
  naive: getImageName('naive', 2),
  paper: getImageName('paper', 2),
  presentation: getImageName('presentation', 2),
  qa: getImageName('qa', 2),
  resume: getImageName('resume', 2),
  table: getImageName('table', 2),
  one: getImageName('one', 2),
  knowledge_graph: getImageName('knowledge-graph', 2),
  tag: getImageName('tag', 2),
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/add-knowledge/components/knowledge-setting/utils.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ImageMap

## Detailed Component Breakdown

### Component/Function: `ImageMap`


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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/utils.ts`, `web/src/pages/add-knowledge/components/knowledge-setting/utils.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [utils.ts_kw.md](./utils.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.478942*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
