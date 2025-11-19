# File Documentation: utils.ts

## File Metadata
- **Path**: `web/src/lib/utils.ts`
- **Type**: TypeScript Source Code
- **Size**: 714 bytes (0.70 KB)
- **Lines**: 25
- **Words**: 83
- **Characters**: 714
- **Last Modified**: 2025-11-19T02:13:24.506585
- **Extension**: `.ts`

## Original Source

```typescript
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function formatBytes(
  bytes: number,
  opts: {
    decimals?: number;
    sizeType?: 'accurate' | 'normal';
  } = {},
) {
  const { decimals = 0, sizeType = 'normal' } = opts;

  const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB'];
  const accurateSizes = ['Bytes', 'KiB', 'MiB', 'GiB', 'TiB'];
  if (bytes === 0) return '0 Byte';
  const i = Math.floor(Math.log(bytes) / Math.log(1024));
  return `${(bytes / Math.pow(1024, i)).toFixed(decimals)} ${
    sizeType === 'accurate' ? accurateSizes[i] ?? 'Bytes' : sizes[i] ?? 'Bytes'
  }`;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/lib/utils.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): cn, formatBytes
**Imports** (2): clsx, tailwind-merge

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `clsx`
- `tailwind-merge`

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

- Potential test files: `web/src/lib/utils.ts`, `web/src/lib/utils.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [utils.ts_kw.md](./utils.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.057982*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
