# Documentation: hook.ts

**Path**: `web/src/pages/dataflow-result/components/parse-editer/hook.ts`  
**Lines**: 31  
**Size**: 733 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useEffect, useRef, useState } from 'react';
import { IJsonContainerProps, IObjContainerProps } from './interface';

export const useParserInit = ({
  initialValue,
}: {
  initialValue:
    | IJsonContainerProps['initialValue']
    | IObjContainerProps['initialValue'];
}) => {
  const [content, setContent] = useState(initialValue);

  useEffect(() => {
    setContent(initialValue);
    console.log('initialValue json parse', initialValue);
  }, [initialValue]);

  const [activeEditIndex, setActiveEditIndex] = useState<number | undefined>(
    undefined,
  );
  const editDivRef = useRef<HTMLDivElement>(null);

  return {
    content,
    setContent,
    activeEditIndex,
    setActiveEditIndex,
    editDivRef,
  };
};

```

## Overview

**Imports** (2 total):
```typescript
import { useEffect, useRef, useState } from 'react';
import { IJsonContainerProps, IObjContainerProps } from './interface';
```

**Functions/Constants** (2): useParserInit, editDivRef


## Detailed Component Walkthrough

### `useParserInit`
**Type**: Function/Component
**Parameters**: `{
  initialValue,
}: {
  initialValue:
    | IJsonContainerProps['initialValue']
    | IObjContainerProps['initialValue'];
}`


## Dependencies and Relationships

**External Dependencies** (1): react
**Relative Imports** (1): ./interface

**Related Files in `web/src/pages/dataflow-result/components/parse-editer/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hook.ts`, `hook_test.ts`