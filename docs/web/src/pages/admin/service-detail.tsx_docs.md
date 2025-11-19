# File Documentation: service-detail.tsx

## File Metadata
- **Path**: `web/src/pages/admin/service-detail.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,327 bytes (2.27 KB)
- **Lines**: 90
- **Words**: 210
- **Characters**: 2,327
- **Last Modified**: 2025-11-19T02:13:24.558585
- **Extension**: `.tsx`

## Original Source

```tsx
import { isPlainObject } from 'lodash';
import { useMemo } from 'react';

import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';

interface ServiceDetailProps {
  content?: any;
}

function ServiceDetail({ content }: ServiceDetailProps) {
  const contentElement = useMemo(() => {
    if (Array.isArray(content) && content.every(isPlainObject)) {
      const headers = Object.keys(content[0]);

      return (
        <Table rootClassName="min-w-max">
          <TableHeader>
            <TableRow>
              {headers.map((header) => (
                <TableHead key={header}>{header}</TableHead>
              ))}
            </TableRow>
          </TableHeader>

          <TableBody>
            {content.map((item) => (
              <TableRow key={item.id as string}>
                {headers.map((header: string) => (
                  <TableCell key={header}>{item[header] as string}</TableCell>
                ))}
              </TableRow>
            ))}
          </TableBody>
        </Table>
      );
    }

    if (isPlainObject(content)) {
      return (
        <dl className="text-sm text-text-primary grid grid-cols-[minmax(20%,auto),1fr] rounded-xl overflow-hidden bg-bg-card">
          {Object.entries<any>(content).map(([key, value]) => (
            <div
              key={key}
              className="contents [:not(:last-child)]>*]border-b-0.5 [:not(:last-child)>*]:border-border-button"
            >
              <dt className="px-4 py-2.5 bg-bg-card">
                <pre>
                  <code>{key}</code>
                </pre>
              </dt>
              <dd className="px-4 py-2.5">
                <pre>
                  <code>{JSON.stringify(value)}</code>
                </pre>
              </dd>
            </div>
          ))}
        </dl>
      );
    }

    if (typeof content === 'string') {
      return (
        <div className="rounded-xl p-4 bg-bg-card text-sm text-text-primary">
          <pre>
            <code>
              {typeof content === 'string'
                ? content
                : JSON.stringify(content, null, 2)}
            </code>
          </pre>
        </div>
      );
    }

    return content;
  }, [content]);

  return contentElement;
}

export default ServiceDetail;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/admin/service-detail.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ServiceDetail
**Imports** (2): lodash, react

## Detailed Component Breakdown

### Component/Function: `ServiceDetail`


## Dependencies & Imports

- `lodash`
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

- Potential test files: `web/src/pages/admin/service-detail.tsx`, `web/src/pages/admin/service-detail.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [service-detail.tsx_kw.md](./service-detail.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.574938*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
