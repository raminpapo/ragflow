# Documentation: label-word-cloud.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/label-word-cloud.tsx`  
**Lines**: 60  
**Size**: 1430 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (3 total):
```typescript
import { useSelectTestingResult } from '@/hooks/knowledge-hooks';
import { Chart } from '@antv/g2';
import { useCallback, useEffect, useMemo, useRef } from 'react';
```

**Functions/Constants** (4): LabelWordCloud, domRef, list, renderWordCloud


## Detailed Component Walkthrough

### `LabelWordCloud`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/knowledge-hooks, @antv/g2, react

**Related Files in `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_label-word-cloud.tsx`, `label-word-cloud_test.tsx`