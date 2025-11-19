# Documentation: parameter-dialog.tsx

**Path**: `web/src/pages/agent/share/parameter-dialog.tsx`  
**Lines**: 31  
**Size**: 862 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Modal } from '@/components/ui/modal/modal';
import { IModalProps } from '@/interfaces/common';
import DebugContent from '@/pages/agent/debug-content';
import { buildBeginInputListFromObject } from '@/pages/agent/form/begin-form/utils';
import { BeginQuery } from '@/pages/agent/interface';

interface IProps extends IModalProps<any> {
  ok(parameters: any[]): void;
  data: Record<string, Omit<BeginQuery, 'key'>>;
}
export function ParameterDialog({ ok, data }: IProps) {
  return (
    <Modal
      open
      title={'Parameter'}
      closable={false}
      showfooter={false}
      maskClosable={false}
    >
      <div className="mb-8">
        <DebugContent
          parameters={buildBeginInputListFromObject(data)}
          ok={ok}
          isNext={false}
          btnText={'Submit'}
        ></DebugContent>
      </div>
    </Modal>
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { Modal } from '@/components/ui/modal/modal';
import { IModalProps } from '@/interfaces/common';
import DebugContent from '@/pages/agent/debug-content';
import { buildBeginInputListFromObject } from '@/pages/agent/form/begin-form/utils';
import { BeginQuery } from '@/pages/agent/interface';
```

**Interfaces** (1): IProps

**Functions/Constants** (1): ParameterDialog


## Detailed Component Walkthrough

### `ParameterDialog`
**Type**: Function/Component
**Parameters**: `{ ok, data }: IProps`


## Dependencies and Relationships

**External Dependencies** (5): @/components/ui/modal/modal, @/interfaces/common, @/pages/agent/debug-content, @/pages/agent/form/begin-form/utils, @/pages/agent/interface

**Related Files in `web/src/pages/agent/share/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_parameter-dialog.tsx`, `parameter-dialog_test.tsx`