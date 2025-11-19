# Documentation: monitoring.tsx

**Path**: `web/src/pages/admin/monitoring.tsx`  
**Lines**: 20  
**Size**: 563 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import Spotlight from '@/components/spotlight';
import { Card, CardContent } from '@/components/ui/card';

function AdminMonitoring() {
  return (
    <Card className="!shadow-none relative h-full border-0.5 border-border-button bg-transparent rounded-xl overflow-x-hidden overflow-y-auto">
      <Spotlight />

      <CardContent className="size-full p-0">
        <iframe
          className="size-full"
          src={`${location.protocol}//${location.hostname}:9090/alerts`}
        />
      </CardContent>
    </Card>
  );
}

export default AdminMonitoring;

```

## Overview

**Imports** (2 total):
```typescript
import Spotlight from '@/components/spotlight';
import { Card, CardContent } from '@/components/ui/card';
```

**Functions/Constants** (1): AdminMonitoring


## Detailed Component Walkthrough

### `AdminMonitoring`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/components/spotlight, @/components/ui/card

**Related Files in `web/src/pages/admin/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_monitoring.tsx`, `monitoring_test.tsx`