# File Documentation: dataset-title.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-title.tsx`
- **Type**: TypeScript React Component
- **Size**: 355 bytes (0.35 KB)
- **Lines**: 16
- **Words**: 39
- **Characters**: 355
- **Last Modified**: 2025-11-19T02:13:24.742588
- **Extension**: `.tsx`

## Original Source

```tsx
import { ReactNode } from 'react';

type TopTitleProps = {
  title: ReactNode;
  description: ReactNode;
};

export function TopTitle({ title, description }: TopTitleProps) {
  return (
    <div className="pb-5">
      <div className="text-2xl font-semibold">{title}</div>
      <p className="text-text-secondary pt-2">{description}</p>
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset-title.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): TopTitle
**Imports** (1): react

## Detailed Component Breakdown

### Component/Function: `TopTitle`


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

- Potential test files: `web/src/pages/dataset/dataset-title.tsx`, `web/src/pages/dataset/dataset-title.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [dataset-title.tsx_kw.md](./dataset-title.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.387071*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
