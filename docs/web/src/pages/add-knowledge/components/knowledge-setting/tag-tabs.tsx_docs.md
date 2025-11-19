# File Documentation: tag-tabs.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/tag-tabs.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,010 bytes (0.99 KB)
- **Lines**: 41
- **Words**: 99
- **Characters**: 1,010
- **Last Modified**: 2025-11-19T02:13:24.546585
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/tag-tabs.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): TagTabs
**Imports** (7): antd, antd/es/segmented, lodash, react, react-i18next, ./tag-table, ./tag-word-cloud

## Detailed Component Breakdown

### Component/Function: `TagContentMap`

### Component/Function: `TagTabs`


## Dependencies & Imports

- `./tag-table`
- `./tag-word-cloud`
- `antd/es/segmented`
- `antd`
- `lodash`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/tag-tabs.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/tag-tabs.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [tag-tabs.tsx_kw.md](./tag-tabs.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.472404*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
