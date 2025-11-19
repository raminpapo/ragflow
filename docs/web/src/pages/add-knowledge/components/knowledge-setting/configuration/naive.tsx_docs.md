# Documentation: naive.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/naive.tsx`  
**Lines**: 44  
**Size**: 1655 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import {
  AutoKeywordsItem,
  AutoQuestionsItem,
} from '@/components/auto-keywords-item';
import { DatasetConfigurationContainer } from '@/components/dataset-configuration-container';
import Delimiter from '@/components/delimiter';
import ExcelToHtml from '@/components/excel-to-html';
import LayoutRecognize from '@/components/layout-recognize';
import MaxTokenNumber from '@/components/max-token-number';
import PageRank from '@/components/page-rank';
import ParseConfiguration from '@/components/parse-configuration';
import GraphRagItems from '@/components/parse-configuration/graph-rag-items';
import { Divider } from 'antd';
import { TagItems } from '../tag-item';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';

export function NaiveConfiguration() {
  return (
    <section className="space-y-4 mb-4">
      <DatasetConfigurationContainer>
        <LayoutRecognize></LayoutRecognize>
        <EmbeddingModelItem></EmbeddingModelItem>
        <ChunkMethodItem></ChunkMethodItem>
        <MaxTokenNumber></MaxTokenNumber>
        <Delimiter></Delimiter>
      </DatasetConfigurationContainer>
      <Divider></Divider>
      <DatasetConfigurationContainer>
        <PageRank></PageRank>
        <AutoKeywordsItem></AutoKeywordsItem>
        <AutoQuestionsItem></AutoQuestionsItem>
        <ExcelToHtml></ExcelToHtml>
        <TagItems></TagItems>
      </DatasetConfigurationContainer>
      <Divider></Divider>
      <DatasetConfigurationContainer>
        <ParseConfiguration></ParseConfiguration>
      </DatasetConfigurationContainer>
      <Divider></Divider>
      <GraphRagItems></GraphRagItems>
    </section>
  );
}

```

## Overview

**Imports** (12 total):
```typescript
import {
import { DatasetConfigurationContainer } from '@/components/dataset-configuration-container';
import Delimiter from '@/components/delimiter';
import ExcelToHtml from '@/components/excel-to-html';
import LayoutRecognize from '@/components/layout-recognize';
import MaxTokenNumber from '@/components/max-token-number';
import PageRank from '@/components/page-rank';
import ParseConfiguration from '@/components/parse-configuration';
import GraphRagItems from '@/components/parse-configuration/graph-rag-items';
import { Divider } from 'antd';
import { TagItems } from '../tag-item';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';
```

**Functions/Constants** (1): NaiveConfiguration


## Detailed Component Walkthrough

### `NaiveConfiguration`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (9): @/components/dataset-configuration-container, @/components/delimiter, @/components/excel-to-html, @/components/layout-recognize, @/components/max-token-number, @/components/page-rank, @/components/parse-configuration, @/components/parse-configuration/graph-rag-items, antd
**Relative Imports** (2): ../tag-item, ./common-item

**Related Files in `web/src/pages/add-knowledge/components/knowledge-setting/configuration/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_naive.tsx`, `naive_test.tsx`