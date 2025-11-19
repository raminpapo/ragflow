# File Documentation: use-handle-name-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/variable-aggregator-form/use-handle-name-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,230 bytes (1.20 KB)
- **Lines**: 40
- **Words**: 111
- **Characters**: 1,230
- **Last Modified**: 2025-11-19T02:13:24.653587
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/variable-aggregator-form/use-handle-name-change.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useHandleNameChange
**Imports** (5): @/components/ui/message, lodash, react, react-hook-form, ./schema

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./schema`
- `@/components/ui/message`
- `lodash`
- `react-hook-form`
- `react`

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

- Potential test files: `web/src/pages/agent/form/variable-aggregator-form/use-handle-name-change.ts`, `web/src/pages/agent/form/variable-aggregator-form/use-handle-name-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [use-handle-name-change.ts_kw.md](./use-handle-name-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.442085*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
