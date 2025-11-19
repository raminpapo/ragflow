# Documentation: used-model.tsx

**Path**: `web/src/pages/user-setting/setting-model/components/used-model.tsx`  
**Lines**: 31  
**Size**: 852 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (3 total):
```typescript
import { LlmItem, useSelectLlmList } from '@/hooks/llm-hooks';
import { t } from 'i18next';
import { ModelProviderCard } from './modal-card';
```

**Functions/Constants** (1): UsedModel


## Detailed Component Walkthrough

### `UsedModel`
**Type**: Function/Component
**Parameters**: `{
  handleAddModel,
  handleEditModel,
}: {
  handleAddModel: (factory: string`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/llm-hooks, i18next
**Relative Imports** (1): ./modal-card

**Related Files in `web/src/pages/user-setting/setting-model/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_used-model.tsx`, `used-model_test.tsx`