# File Documentation: date.ts

## File Metadata
- **Path**: `web/src/utils/date.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,384 bytes (1.35 KB)
- **Lines**: 64
- **Words**: 172
- **Characters**: 1,384
- **Last Modified**: 2025-11-19T02:13:24.855589
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/utils/date.ts`.

Contains 0 class(es) and approximately 8 function(s).

## Structure Analysis

**Exports** (8): formatDate, formatTime, today, lastDay, lastWeek, formatPureDate, formatStandardDate, formatSecondsToHumanReadable
**Imports** (1): dayjs

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `dayjs`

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

- Potential test files: `web/src/utils/date.ts`, `web/src/utils/date.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [date.ts_kw.md](./date.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.443621*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
