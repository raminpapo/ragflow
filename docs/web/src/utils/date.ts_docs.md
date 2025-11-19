# Documentation: date.ts

**Path**: `web/src/utils/date.ts`  
**Lines**: 64  
**Size**: 1384 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import dayjs from 'dayjs';

export function formatDate(date: any) {
  if (!date) {
    return '';
  }
  return dayjs(date).format('DD/MM/YYYY HH:mm:ss');
}

export function formatTime(date: any) {
  if (!date) {
    return '';
  }
  return dayjs(date).format('HH:mm:ss');
}

export function today() {
  return formatDate(dayjs());
}

export function lastDay() {
  return formatDate(dayjs().subtract(1, 'days'));
}

export function lastWeek() {
  return formatDate(dayjs().subtract(1, 'weeks'));
}

export function formatPureDate(date: any) {
  if (!date) {
    return '';
  }
  return dayjs(date).format('DD/MM/YYYY');
}

export function formatStandardDate(date: any) {
  if (!date) {
    return '';
  }
  const parsedDate = dayjs(date);
  if (!parsedDate.isValid()) {
    return '';
  }
  return parsedDate.format('YYYY-MM-DD');
}

export function formatSecondsToHumanReadable(seconds: number): string {
  if (isNaN(seconds) || seconds < 0) {
    return '0s';
  }

  const h = Math.floor(seconds / 3600);
  const m = Math.floor((seconds % 3600) / 60);
  // const s = toFixed(seconds % 60, 3);
  const s = seconds % 60;
  const formattedSeconds = s === 0 ? '0' : s.toFixed(3).replace(/\.?0+$/, '');
  const parts = [];
  if (h > 0) parts.push(`${h}h `);
  if (m > 0) parts.push(`${m}m `);
  if (s || parts.length === 0) parts.push(`${formattedSeconds}s`);

  return parts.join('');
}

```

## Overview

**Imports** (1 total):
```typescript
import dayjs from 'dayjs';
```

**Functions/Constants** (15): formatDate, formatTime, today, lastDay, lastWeek, formatPureDate, formatStandardDate, parsedDate, formatSecondsToHumanReadable, h, m, s, s, formattedSeconds, parts


## Detailed Component Walkthrough

### `formatDate`
**Type**: Function/Component
**Parameters**: `date: any`

### `formatTime`
**Type**: Function/Component
**Parameters**: `date: any`

### `today`
**Type**: Function/Component

### `lastDay`
**Type**: Function/Component

### `lastWeek`
**Type**: Function/Component

### `formatPureDate`
**Type**: Function/Component
**Parameters**: `date: any`

### `formatStandardDate`
**Type**: Function/Component
**Parameters**: `date: any`

### `formatSecondsToHumanReadable`
**Type**: Function/Component
**Parameters**: `seconds: number`


## Dependencies and Relationships

**External Dependencies** (1): dayjs

**Related Files in `web/src/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_date.ts`, `date_test.ts`