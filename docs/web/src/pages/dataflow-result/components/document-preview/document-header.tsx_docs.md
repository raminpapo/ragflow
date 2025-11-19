# File Documentation: document-header.tsx

## File Metadata
- **Path**: `web/src/pages/dataflow-result/components/document-preview/document-header.tsx`
- **Type**: TypeScript React Component
- **Size**: 521 bytes (0.51 KB)
- **Lines**: 22
- **Words**: 57
- **Characters**: 517
- **Last Modified**: 2025-11-19T02:13:24.719587
- **Extension**: `.tsx`

## Original Source

```tsx
import { formatDate } from '@/utils/date';
import { formatBytes } from '@/utils/file-util';

type Props = {
  size: number;
  name: string;
  create_date: string;
};

export default ({ size, name, create_date }: Props) => {
  const sizeName = formatBytes(size);
  const dateStr = formatDate(create_date);
  return (
    <div>
      <h2 className="text-[16px]">{name}</h2>
      <div className="text-text-secondary text-[12px] pt-[5px]">
        Size：{sizeName} Uploaded Time：{dateStr}
      </div>
    </div>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataflow-result/components/document-preview/document-header.tsx`.

## Structure Analysis

**Exports** (1): default
**Imports** (2): @/utils/date, @/utils/file-util

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/utils/date`
- `@/utils/file-util`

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

- Potential test files: `web/src/pages/dataflow-result/components/document-preview/document-header.tsx`, `web/src/pages/dataflow-result/components/document-preview/document-header.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [document-header.tsx_kw.md](./document-header.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.124507*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
