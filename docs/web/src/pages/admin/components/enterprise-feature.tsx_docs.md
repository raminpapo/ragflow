# Documentation: enterprise-feature.tsx

**Path**: `web/src/pages/admin/components/enterprise-feature.tsx`  
**Lines**: 14  
**Size**: 274 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { IS_ENTERPRISE } from '../utils';

export default function EnterpriseFeature({
  children,
}: {
  children: React.ReactNode | (() => React.ReactNode);
}) {
  return IS_ENTERPRISE
    ? typeof children === 'function'
      ? children()
      : children
    : null;
}

```

## Overview

**Imports** (1 total):
```typescript
import { IS_ENTERPRISE } from '../utils';
```

**Functions/Constants** (1): EnterpriseFeature


## Detailed Component Walkthrough

### `EnterpriseFeature`
**Type**: Function/Component
**Parameters**: `{
  children,
}: {
  children: React.ReactNode | ((`


## Dependencies and Relationships

**Relative Imports** (1): ../utils

**Related Files in `web/src/pages/admin/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_enterprise-feature.tsx`, `enterprise-feature_test.tsx`