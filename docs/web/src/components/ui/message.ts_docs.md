# Documentation: message.ts

**Path**: `web/src/components/ui/message.ts`  
**Lines**: 36  
**Size**: 678 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (1 total):
```typescript
import { toast } from 'sonner';
```

**Functions/Constants** (2): duration, message


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): sonner

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_message.ts`, `message_test.ts`