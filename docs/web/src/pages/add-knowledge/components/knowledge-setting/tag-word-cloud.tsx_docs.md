# File Documentation: tag-word-cloud.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/tag-word-cloud.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,645 bytes (1.61 KB)
- **Lines**: 63
- **Words**: 158
- **Characters**: 1,645
- **Last Modified**: 2025-11-19T02:13:24.546585
- **Extension**: `.tsx`

## Original Source

```tsx
import { useFetchTagList } from '@/hooks/knowledge-hooks';
import { Chart } from '@antv/g2';
import { sumBy } from 'lodash';
import { useCallback, useEffect, useMemo, useRef } from 'react';

export function TagWordCloud() {
  const domRef = useRef<HTMLDivElement>(null);
  let chartRef = useRef<Chart>();
  const { list } = useFetchTagList();

  const { list: tagList } = useMemo(() => {
    const nextList = list.sort((a, b) => b[1] - a[1]).slice(0, 256);

    return {
      list: nextList.map((x) => ({ text: x[0], value: x[1], name: x[0] })),
      sumValue: sumBy(nextList, (x: [string, number]) => x[1]),
      length: nextList.length,
    };
  }, [list]);

  const renderWordCloud = useCallback(() => {
    if (domRef.current) {
      chartRef.current = new Chart({ container: domRef.current });

      chartRef.current.options({
        type: 'wordCloud',
        autoFit: true,
        layout: {
          fontSize: [10, 50],
          // fontSize: (d: any) => {
          //   if (d.value) {
          //     return (d.value / sumValue) * 100 * (length / 10);
          //   }
          //   return 0;
          // },
        },
        data: {
          type: 'inline',
          value: tagList,
        },
        encode: { color: 'text' },
        legend: false,
        tooltip: {
          title: 'name', // title
          items: ['value'], // data item
        },
      });

      chartRef.current.render();
    }
  }, [tagList]);

  useEffect(() => {
    renderWordCloud();

    return () => {
      chartRef.current?.destroy();
    };
  }, [renderWordCloud]);

  return <div ref={domRef} className="w-full h-[38vh]"></div>;
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/tag-word-cloud.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): TagWordCloud
**Imports** (4): @/hooks/knowledge-hooks, @antv/g2, lodash, react

## Detailed Component Breakdown

### Component/Function: `TagWordCloud`


## Dependencies & Imports

- `@/hooks/knowledge-hooks`
- `@antv/g2`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/tag-word-cloud.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/tag-word-cloud.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [tag-word-cloud.tsx_kw.md](./tag-word-cloud.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.475527*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
