# Documentation: embed-container.tsx

**Path**: `web/src/components/embed-container.tsx`  
**Lines**: 49  
**Size**: 1509 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useFetchAppConf } from '@/hooks/logic-hooks';
import { RefreshCcw } from 'lucide-react';
import { PropsWithChildren } from 'react';
import { RAGFlowAvatar } from './ragflow-avatar';
import { Button } from './ui/button';

type EmbedContainerProps = {
  title: string;
  avatar?: string;
  handleReset?(): void;
} & PropsWithChildren;

export function EmbedContainer({
  title,
  avatar,
  children,
  handleReset,
}: EmbedContainerProps) {
  const appConf = useFetchAppConf();

  return (
    <section className="h-[100vh] flex justify-center items-center">
      <div className="w-40 flex gap-2 absolute left-3 top-12 items-center">
        <img src="/logo.svg" alt="" />
        <span className="text-2xl font-bold">{appConf.appName}</span>
      </div>
      <div className=" w-[80vw] border rounded-lg">
        <div className="flex justify-between items-center border-b p-3">
          <div className="flex gap-2 items-center">
            <RAGFlowAvatar avatar={avatar} name={title} isPerson />
            <div className="text-xl text-foreground">{title}</div>
          </div>
          <Button
            variant={'secondary'}
            className="text-sm text-foreground cursor-pointer"
            onClick={handleReset}
          >
            <div className="flex gap-1 items-center">
              <RefreshCcw size={14} />
              <span className="text-lg ">Reset</span>
            </div>
          </Button>
        </div>
        {children}
      </div>
    </section>
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { useFetchAppConf } from '@/hooks/logic-hooks';
import { RefreshCcw } from 'lucide-react';
import { PropsWithChildren } from 'react';
import { RAGFlowAvatar } from './ragflow-avatar';
import { Button } from './ui/button';
```

**Type Definitions** (1): EmbedContainerProps

**Functions/Constants** (2): EmbedContainer, appConf


## Detailed Component Walkthrough

### `EmbedContainer`
**Type**: Function/Component
**Parameters**: `{
  title,
  avatar,
  children,
  handleReset,
}: EmbedContainerProps`


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/logic-hooks, lucide-react, react
**Relative Imports** (2): ./ragflow-avatar, ./ui/button

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_embed-container.tsx`, `embed-container_test.tsx`