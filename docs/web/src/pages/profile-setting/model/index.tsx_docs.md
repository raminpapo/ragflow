# Documentation: index.tsx

**Path**: `web/src/pages/profile-setting/model/index.tsx`  
**Lines**: 45  
**Size**: 1556 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import {
  AddModelCard,
  ModelLibraryCard,
  SystemModelSetting,
} from './model-card';

const addedModelList = new Array(4).fill(1);

const modelLibraryList = new Array(4).fill(1);

export default function ModelManagement() {
  return (
    <section className="p-8 space-y-8 ">
      <div className="flex justify-between items-center ">
        <h1 className="text-4xl font-bold">Team management</h1>
        <Button>Unfinished</Button>
      </div>
      <div className="max-h-[84vh] overflow-auto">
        <SystemModelSetting></SystemModelSetting>
        <section className="mt-6">
          <h2 className="text-2xl font-semibold mb-3">Added model</h2>
          <div className="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-4 2xl:grid-cols-4 gap-4">
            {addedModelList.map((x, idx) => (
              <AddModelCard key={idx}></AddModelCard>
            ))}
          </div>
        </section>
        <section className="mt-6">
          <div className="flex justify-between items-center mb-3">
            <h2 className="text-2xl font-semibold ">Model library</h2>
            <Input placeholder="search" className="w-1/5"></Input>
          </div>
          <div className="grid grid-cols-2 lg:grid-cols-4 xl:grid-cols-6 2xl:grid-cols-8 gap-4">
            {modelLibraryList.map((x, idx) => (
              <ModelLibraryCard key={idx}></ModelLibraryCard>
            ))}
          </div>
        </section>
      </div>
    </section>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import {
```

**Functions/Constants** (3): addedModelList, modelLibraryList, ModelManagement


## Detailed Component Walkthrough

### `ModelManagement`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/components/ui/button, @/components/ui/input

**Related Files in `web/src/pages/profile-setting/model/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`