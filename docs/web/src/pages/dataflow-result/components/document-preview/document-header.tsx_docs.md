# Documentation: document-header.tsx

**Path**: `web/src/pages/dataflow-result/components/document-preview/document-header.tsx`  
**Lines**: 22  
**Size**: 517 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { formatDate } from '@/utils/date';
import { formatBytes } from '@/utils/file-util';

type Props = {
  size: number;
  name: string;
  create_date: string;
};

export default ({ size, name, create_date }: Props) => {
  const sizeName = formatBytes(size);
  const dateStr = formatDate(create_date);
  return (
    <div>
      <h2 className="text-[16px]">{name}</h2>
      <div className="text-text-secondary text-[12px] pt-[5px]">
        Size：{sizeName} Uploaded Time：{dateStr}
      </div>
    </div>
  );
};

```

## Overview

**Imports** (2 total):
```typescript
import { formatDate } from '@/utils/date';
import { formatBytes } from '@/utils/file-util';
```

**Type Definitions** (1): Props

**Functions/Constants** (2): sizeName, dateStr


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (2): @/utils/date, @/utils/file-util

**Related Files in `web/src/pages/dataflow-result/components/document-preview/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_document-header.tsx`, `document-header_test.tsx`