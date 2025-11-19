# Documentation: mindmap-drawer.tsx

**Path**: `web/src/pages/next-search/mindmap-drawer.tsx`  
**Lines**: 51  
**Size**: 1430 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import IndentedTree from '@/components/indented-tree/indented-tree';
import { Progress } from '@/components/ui/progress';
import { IModalProps } from '@/interfaces/common';
import { X } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { usePendingMindMap } from '../search/hooks';

interface IProps extends IModalProps<any> {
  data: any;
}

const MindMapDrawer = ({ data, hideModal, loading }: IProps) => {
  const { t } = useTranslation();
  const percent = usePendingMindMap();
  return (
    <div className="w-full h-full">
      <div className="flex w-full justify-between items-center mb-2">
        <div className="text-text-primary font-medium text-base">
          {t('chunk.mind')}
        </div>
        <X
          className="text-text-primary cursor-pointer"
          size={16}
          onClick={() => {
            hideModal?.();
          }}
        />
      </div>
      {loading && (
        <div className=" rounded-lg p-4 w-full h-full">
          <Progress value={percent} className="h-1 flex-1 min-w-10" />
        </div>
      )}
      {!loading && (
        <div className="bg-bg-card rounded-lg p-4 w-full h-full">
          <IndentedTree
            data={data}
            show
            style={{
              width: '100%',
              height: '100%',
            }}
          ></IndentedTree>
        </div>
      )}
    </div>
  );
};

export default MindMapDrawer;

```

## Overview

**Imports** (6 total):
```typescript
import IndentedTree from '@/components/indented-tree/indented-tree';
import { Progress } from '@/components/ui/progress';
import { IModalProps } from '@/interfaces/common';
import { X } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { usePendingMindMap } from '../search/hooks';
```

**Interfaces** (1): IProps

**Functions/Constants** (2): MindMapDrawer, percent


## Detailed Component Walkthrough

### `MindMapDrawer`
**Type**: Function/Component
**Parameters**: `{ data, hideModal, loading }: IProps`


## Dependencies and Relationships

**External Dependencies** (5): @/components/indented-tree/indented-tree, @/components/ui/progress, @/interfaces/common, lucide-react, react-i18next
**Relative Imports** (1): ../search/hooks

**Related Files in `web/src/pages/next-search/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_mindmap-drawer.tsx`, `mindmap-drawer_test.tsx`