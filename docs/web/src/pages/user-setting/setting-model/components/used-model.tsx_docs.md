# File Documentation: used-model.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/setting-model/components/used-model.tsx`
- **Type**: TypeScript React Component
- **Size**: 852 bytes (0.83 KB)
- **Lines**: 31
- **Words**: 81
- **Characters**: 852
- **Last Modified**: 2025-11-19T02:13:24.823589
- **Extension**: `.tsx`

## Original Source

```tsx
import { LlmItem, useSelectLlmList } from '@/hooks/llm-hooks';
import { t } from 'i18next';
import { ModelProviderCard } from './modal-card';

export const UsedModel = ({
  handleAddModel,
  handleEditModel,
}: {
  handleAddModel: (factory: string) => void;
  handleEditModel: (model: any, factory: LlmItem) => void;
}) => {
  const { factoryList, myLlmList: llmList, loading } = useSelectLlmList();
  return (
    <div className="flex flex-col w-full gap-5 mb-4">
      <div className="text-text-primary text-2xl font-medium mb-2 mt-4">
        {t('setting.addedModels')}
      </div>
      {llmList.map((llm) => {
        return (
          <ModelProviderCard
            key={llm.name}
            item={llm}
            clickApiKey={handleAddModel}
            handleEditModel={handleEditModel}
          />
        );
      })}
    </div>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/setting-model/components/used-model.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): UsedModel
**Imports** (3): @/hooks/llm-hooks, i18next, ./modal-card

## Detailed Component Breakdown

### Component/Function: `UsedModel`


## Dependencies & Imports

- `./modal-card`
- `@/hooks/llm-hooks`
- `i18next`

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

- Potential test files: `web/src/pages/user-setting/setting-model/components/used-model.tsx`, `web/src/pages/user-setting/setting-model/components/used-model.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [used-model.tsx_kw.md](./used-model.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.196011*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
