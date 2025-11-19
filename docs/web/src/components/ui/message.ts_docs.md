# File Documentation: message.ts

## File Metadata
- **Path**: `web/src/components/ui/message.ts`
- **Type**: TypeScript Source Code
- **Size**: 678 bytes (0.66 KB)
- **Lines**: 36
- **Words**: 61
- **Characters**: 678
- **Last Modified**: 2025-11-19T02:13:24.471585
- **Extension**: `.ts`

## Original Source

```typescript
import { toast } from 'sonner';

const duration = { duration: 1500 };

const message = {
  success: (msg: string) => {
    toast.success(msg, {
      position: 'top-center',
      closeButton: false,
      ...duration,
    });
  },
  error: (msg: string) => {
    toast.error(msg, {
      position: 'top-center',
      closeButton: false,
      ...duration,
    });
  },
  warning: (msg: string) => {
    toast.warning(msg, {
      position: 'top-center',
      closeButton: false,
      ...duration,
    });
  },
  info: (msg: string) => {
    toast.info(msg, {
      position: 'top-center',
      closeButton: false,
      ...duration,
    });
  },
};
export default message;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/components/ui/message.ts`.

## Structure Analysis

**Exports** (1): message
**Imports** (1): sonner

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `sonner`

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

- Potential test files: `web/src/components/ui/message.ts`, `web/src/components/ui/message.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [message.ts_kw.md](./message.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.622715*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
