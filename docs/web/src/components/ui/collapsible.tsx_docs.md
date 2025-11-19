# Documentation: collapsible.tsx

**Path**: `web/src/components/ui/collapsible.tsx`  
**Lines**: 12  
**Size**: 335 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
'use client';

import * as CollapsiblePrimitive from '@radix-ui/react-collapsible';

const Collapsible = CollapsiblePrimitive.Root;

const CollapsibleTrigger = CollapsiblePrimitive.CollapsibleTrigger;

const CollapsibleContent = CollapsiblePrimitive.CollapsibleContent;

export { Collapsible, CollapsibleContent, CollapsibleTrigger };

```

## Overview

**Imports** (1 total):
```typescript
import * as CollapsiblePrimitive from '@radix-ui/react-collapsible';
```

**Functions/Constants** (3): Collapsible, CollapsibleTrigger, CollapsibleContent


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): @radix-ui/react-collapsible

**Related Files in `web/src/components/ui/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_collapsible.tsx`, `collapsible_test.tsx`