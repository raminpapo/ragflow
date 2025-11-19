# Documentation: use-handle-name-change.ts

**Path**: `web/src/pages/agent/form/variable-aggregator-form/use-handle-name-change.ts`  
**Lines**: 40  
**Size**: 1230 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import message from '@/components/ui/message';
import { trim } from 'lodash';
import { ChangeEvent, useCallback, useEffect, useState } from 'react';
import { useFormContext } from 'react-hook-form';
import { VariableAggregatorFormSchemaType } from './schema';

export const useHandleNameChange = (previousName: string) => {
  const [name, setName] = useState<string>('');
  const form = useFormContext<VariableAggregatorFormSchemaType>();

  const handleNameBlur = useCallback(() => {
    const names = form.getValues('groups');
    const existsSameName = names.some((x) => x.group_name === name);
    if (trim(name) === '' || existsSameName) {
      if (existsSameName && previousName !== name) {
        message.error('The name cannot be repeated');
      }
      setName(previousName);
      return previousName;
    }
    return name;
  }, [form, name, previousName]);

  const handleNameChange = useCallback((e: ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    const filteredValue = value.replace(/[^a-zA-Z0-9_]/g, '');
    setName(filteredValue);
  }, []);

  useEffect(() => {
    setName(previousName);
  }, [previousName]);

  return {
    name,
    handleNameBlur,
    handleNameChange,
  };
};

```

## Overview

**Imports** (5 total):
```typescript
import message from '@/components/ui/message';
import { trim } from 'lodash';
import { ChangeEvent, useCallback, useEffect, useState } from 'react';
import { useFormContext } from 'react-hook-form';
import { VariableAggregatorFormSchemaType } from './schema';
```

**Functions/Constants** (8): useHandleNameChange, form, handleNameBlur, names, existsSameName, handleNameChange, value, filteredValue


## Detailed Component Walkthrough

### `useHandleNameChange`
**Type**: Function/Component
**Parameters**: `previousName: string`


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/message, lodash, react, react-hook-form
**Relative Imports** (1): ./schema

**Related Files in `web/src/pages/agent/form/variable-aggregator-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-handle-name-change.ts`, `use-handle-name-change_test.ts`