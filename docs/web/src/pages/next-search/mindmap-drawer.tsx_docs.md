# File Documentation: mindmap-drawer.tsx

## File Metadata
- **Path**: `web/src/pages/next-search/mindmap-drawer.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,430 bytes (1.40 KB)
- **Lines**: 51
- **Words**: 148
- **Characters**: 1,430
- **Last Modified**: 2025-11-19T02:13:24.792588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-search/mindmap-drawer.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): MindMapDrawer
**Imports** (6): @/components/indented-tree/indented-tree, @/components/ui/progress, @/interfaces/common, lucide-react, react-i18next, ../search/hooks

## Detailed Component Breakdown

### Component/Function: `MindMapDrawer`


## Dependencies & Imports

- `../search/hooks`
- `@/components/indented-tree/indented-tree`
- `@/components/ui/progress`
- `@/interfaces/common`
- `lucide-react`
- `react-i18next`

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

- Potential test files: `web/src/pages/next-search/mindmap-drawer.tsx`, `web/src/pages/next-search/mindmap-drawer.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [mindmap-drawer.tsx_kw.md](./mindmap-drawer.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.902190*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
