# Documentation: tag-tabs.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-setting/tag-tabs.tsx`  
**Lines**: 41  
**Size**: 1010 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Segmented } from 'antd';
import { SegmentedLabeledOption } from 'antd/es/segmented';
import { upperFirst } from 'lodash';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { TagTable } from './tag-table';
import { TagWordCloud } from './tag-word-cloud';

enum TagType {
  Cloud = 'cloud',
  Table = 'table',
}

const TagContentMap = {
  [TagType.Cloud]: <TagWordCloud></TagWordCloud>,
  [TagType.Table]: <TagTable></TagTable>,
};

export function TagTabs() {
  const [value, setValue] = useState<TagType>(TagType.Cloud);
  const { t } = useTranslation();

  const options: SegmentedLabeledOption[] = [TagType.Cloud, TagType.Table].map(
    (x) => ({
      label: t(`knowledgeConfiguration.tag${upperFirst(x)}`),
      value: x,
    }),
  );

  return (
    <section className="mt-4">
      <Segmented
        value={value}
        options={options}
        onChange={(val) => setValue(val as TagType)}
      />
      {TagContentMap[value]}
    </section>
  );
}

```

## Overview

**Imports** (7 total):
```typescript
import { Segmented } from 'antd';
import { SegmentedLabeledOption } from 'antd/es/segmented';
import { upperFirst } from 'lodash';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { TagTable } from './tag-table';
import { TagWordCloud } from './tag-word-cloud';
```

**Functions/Constants** (3): TagContentMap, TagTabs, options


## Detailed Component Walkthrough

### `TagTabs`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): antd, antd/es/segmented, lodash, react, react-i18next
**Relative Imports** (2): ./tag-table, ./tag-word-cloud

**Related Files in `web/src/pages/add-knowledge/components/knowledge-setting/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_tag-tabs.tsx`, `tag-tabs_test.tsx`