# File Documentation: checkbox-sets.tsx

## File Metadata
- **Path**: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-result-bar/checkbox-sets.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,724 bytes (2.66 KB)
- **Lines**: 86
- **Words**: 261
- **Characters**: 2,724
- **Last Modified**: 2025-11-19T02:13:24.701587
- **Extension**: `.tsx`

## Original Source

```tsx
import { Checkbox } from '@/components/ui/checkbox';
import { Label } from '@/components/ui/label';
import { Ban, CircleCheck, Trash2 } from 'lucide-react';
import { useCallback, useMemo } from 'react';
import { useTranslation } from 'react-i18next';

type ICheckboxSetProps = {
  selectAllChunk: (e: any) => void;
  removeChunk: (e?: any) => void;
  switchChunk: (available: number) => void;
  checked: boolean;
  selectedChunkIds: string[];
};
export default (props: ICheckboxSetProps) => {
  const {
    selectAllChunk,
    removeChunk,
    switchChunk,
    checked,
    selectedChunkIds,
  } = props;
  const { t } = useTranslation();
  const handleSelectAllCheck = useCallback(
    (e: any) => {
      console.log('eee=', e);
      selectAllChunk(e);
    },
    [selectAllChunk],
  );

  const handleDeleteClick = useCallback(() => {
    removeChunk();
  }, [removeChunk]);

  const handleEnabledClick = useCallback(() => {
    switchChunk(1);
  }, [switchChunk]);

  const handleDisabledClick = useCallback(() => {
    switchChunk(0);
  }, [switchChunk]);

  const isSelected = useMemo(() => {
    return selectedChunkIds?.length > 0;
  }, [selectedChunkIds]);

  return (
    <div className="flex gap-[40px] py-4 px-2">
      <div className="flex items-center gap-3 cursor-pointer text-muted-foreground hover:text-text-primary">
        <Checkbox
          id="all_chunks_checkbox"
          onCheckedChange={handleSelectAllCheck}
          checked={checked}
          className=" data-[state=checked]:bg-text-primary data-[state=checked]:border-text-primary data-[state=checked]:text-bg-base  border-muted-foreground text-muted-foreground hover:text-bg-base hover:border-text-primary "
        />
        <Label htmlFor="all_chunks_checkbox">{t('chunk.selectAll')}</Label>
      </div>
      {isSelected && (
        <>
          <div
            className="flex items-center cursor-pointer text-muted-foreground hover:text-text-primary"
            onClick={handleEnabledClick}
          >
            <CircleCheck size={16} />
            <span className="block ml-1">{t('chunk.enable')}</span>
          </div>
          <div
            className="flex items-center cursor-pointer text-muted-foreground hover:text-text-primary"
            onClick={handleDisabledClick}
          >
            <Ban size={16} />
            <span className="block ml-1">{t('chunk.disable')}</span>
          </div>
          <div
            className="flex items-center cursor-pointer text-red-400 hover:text-red-500"
            onClick={handleDeleteClick}
          >
            <Trash2 size={16} />
            <span className="block ml-1">{t('chunk.delete')}</span>
          </div>
        </>
      )}
    </div>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-result-bar/checkbox-sets.tsx`.

## Structure Analysis

**Exports** (1): default
**Imports** (5): @/components/ui/checkbox, @/components/ui/label, lucide-react, react, react-i18next

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/ui/checkbox`
- `@/components/ui/label`
- `lucide-react`
- `react-i18next`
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

- Potential test files: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-result-bar/checkbox-sets.tsx`, `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-result-bar/checkbox-sets.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [checkbox-sets.tsx_kw.md](./checkbox-sets.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.974427*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
