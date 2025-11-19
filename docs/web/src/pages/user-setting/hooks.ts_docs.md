# Documentation: hooks.ts

**Path**: `web/src/pages/user-setting/hooks.ts`  
**Lines**: 20  
**Size**: 502 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { Form } from 'antd';
import { useEffect, useState } from 'react';

export const useValidateSubmittable = () => {
  const [form] = Form.useForm();
  const [submittable, setSubmittable] = useState<boolean>(false);

  // Watch all values
  const values = Form.useWatch([], form);

  useEffect(() => {
    form
      .validateFields({ validateOnly: true })
      .then(() => setSubmittable(true))
      .catch(() => setSubmittable(false));
  }, [form, values]);

  return { submittable, form };
};

```

## Overview

**Imports** (2 total):
```typescript
import { Form } from 'antd';
import { useEffect, useState } from 'react';
```

**Functions/Constants** (2): useValidateSubmittable, values


## Detailed Component Walkthrough

### `useValidateSubmittable`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): antd, react

**Related Files in `web/src/pages/user-setting/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hooks.ts`, `hooks_test.ts`