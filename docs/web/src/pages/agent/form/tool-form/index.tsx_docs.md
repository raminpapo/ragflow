# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/tool-form/index.tsx`  
**Lines**: 24  
**Size**: 543 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { memo } from 'react';
import useGraphStore from '../../store';
import { ToolFormConfigMap } from './constant';
import MCPForm from './mcp-form';

const EmptyContent = () => <div></div>;

function ToolForm() {
  const clickedToolId = useGraphStore((state) => state.clickedToolId);

  const ToolForm =
    ToolFormConfigMap[clickedToolId as keyof typeof ToolFormConfigMap] ??
    MCPForm ??
    EmptyContent;

  return (
    <section>
      <ToolForm key={clickedToolId}></ToolForm>
    </section>
  );
}

export default memo(ToolForm);

```

## Overview

**Imports** (4 total):
```typescript
import { memo } from 'react';
import useGraphStore from '../../store';
import { ToolFormConfigMap } from './constant';
import MCPForm from './mcp-form';
```

**Functions/Constants** (4): EmptyContent, ToolForm, clickedToolId, ToolForm


## Detailed Component Walkthrough

### `EmptyContent`
**Type**: Function/Component

### `ToolForm`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): react
**Relative Imports** (3): ../../store, ./constant, ./mcp-form

**Related Files in `web/src/pages/agent/form/tool-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`