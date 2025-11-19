# File Documentation: label-word-cloud.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/label-word-cloud.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,430 bytes (1.40 KB)
- **Lines**: 60
- **Words**: 130
- **Characters**: 1,430
- **Last Modified**: 2025-11-19T02:13:24.550586
- **Extension**: `.tsx`

## Original Source

```tsx
import { useSelectTestingResult } from '@/hooks/knowledge-hooks';
import { Chart } from '@antv/g2';
import { useCallback, useEffect, useMemo, useRef } from 'react';

export function LabelWordCloud() {
  const domRef = useRef<HTMLDivElement>(null);
  let chartRef = useRef<Chart>();
  const { labels } = useSelectTestingResult();

  const list = useMemo(() => {
    if (!labels) {
      return [];
    }

    return Object.keys(labels).reduce<
      Array<{ text: string; name: string; value: number }>
    >((pre, cur) => {
      pre.push({ name: cur, text: cur, value: labels[cur] });

      return pre;
    }, []);
  }, [labels]);

  const renderWordCloud = useCallback(() => {
    if (domRef.current && list.length) {
      chartRef.current = new Chart({ container: domRef.current });

      chartRef.current.options({
        type: 'wordCloud',
        autoFit: true,
        layout: {
          fontSize: [6, 15],
        },
        data: {
          type: 'inline',
          value: list,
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
  }, [list]);

  useEffect(() => {
    renderWordCloud();

    return () => {
      chartRef.current?.destroy();
    };
  }, [renderWordCloud]);

  return <div ref={domRef} className="w-full h-[13vh]"></div>;
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/label-word-cloud.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): LabelWordCloud
**Imports** (3): @/hooks/knowledge-hooks, @antv/g2, react

## Detailed Component Breakdown

### Component/Function: `LabelWordCloud`


## Dependencies & Imports

- `@/hooks/knowledge-hooks`
- `@antv/g2`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/label-word-cloud.tsx`, `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/label-word-cloud.tsx`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

5 keywords identified. See [label-word-cloud.tsx_kw.md](./label-word-cloud.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.504262*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
