# File Documentation: stats-chart.tsx

## File Metadata
- **Path**: `web/src/components/api-service/chat-overview-modal/stats-chart.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,270 bytes (1.24 KB)
- **Lines**: 41
- **Words**: 114
- **Characters**: 1,270
- **Last Modified**: 2025-11-19T02:13:24.393584
- **Extension**: `.tsx`

## Original Source

```tsx
import LineChart from '@/components/line-chart';
import { useTranslate } from '@/hooks/common-hooks';
import { IStats } from '@/interfaces/database/chat';
import { formatDate } from '@/utils/date';
import camelCase from 'lodash/camelCase';
import { useSelectChartStatsList } from '../hooks';

import styles from './index.less';

const StatsLineChart = ({ statsType }: { statsType: keyof IStats }) => {
  const { t } = useTranslate('chat');
  const chartList = useSelectChartStatsList();
  const list =
    chartList[statsType]?.map((x) => ({
      ...x,
      xAxis: formatDate(x.xAxis),
    })) ?? [];

  return (
    <div className={styles.chartItem}>
      <b className={styles.chartLabel}>{t(camelCase(statsType))}</b>
      <LineChart data={list}></LineChart>
    </div>
  );
};

const StatsChart = () => {
  return (
    <div className={styles.chartWrapper}>
      <StatsLineChart statsType={'pv'}></StatsLineChart>
      <StatsLineChart statsType={'round'}></StatsLineChart>
      <StatsLineChart statsType={'speed'}></StatsLineChart>
      <StatsLineChart statsType={'thumb_up'}></StatsLineChart>
      <StatsLineChart statsType={'tokens'}></StatsLineChart>
      <StatsLineChart statsType={'uv'}></StatsLineChart>
    </div>
  );
};

export default StatsChart;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/api-service/chat-overview-modal/stats-chart.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): StatsChart
**Imports** (7): @/components/line-chart, @/hooks/common-hooks, @/interfaces/database/chat, @/utils/date, lodash/camelCase, ../hooks, ./index.less

## Detailed Component Breakdown

### Component/Function: `StatsLineChart`

### Component/Function: `StatsChart`


## Dependencies & Imports

- `../hooks`
- `./index.less`
- `@/components/line-chart`
- `@/hooks/common-hooks`
- `@/interfaces/database/chat`
- `@/utils/date`
- `lodash/camelCase`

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

- Potential test files: `web/src/components/api-service/chat-overview-modal/stats-chart.tsx`, `web/src/components/api-service/chat-overview-modal/stats-chart.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [stats-chart.tsx_kw.md](./stats-chart.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.892894*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
