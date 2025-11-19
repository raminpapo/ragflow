# File Documentation: naive.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/naive.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,655 bytes (1.62 KB)
- **Lines**: 44
- **Words**: 124
- **Characters**: 1,655
- **Last Modified**: 2025-11-19T02:13:24.539585
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/configuration/naive.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): NaiveConfiguration
**Imports** (11): @/components/dataset-configuration-container, @/components/delimiter, @/components/excel-to-html, @/components/layout-recognize, @/components/max-token-number, @/components/page-rank, @/components/parse-configuration, @/components/parse-configuration/graph-rag-items, antd, ../tag-item, ./common-item

## Detailed Component Breakdown

### Component/Function: `NaiveConfiguration`


## Dependencies & Imports

- `../tag-item`
- `./common-item`
- `@/components/dataset-configuration-container`
- `@/components/delimiter`
- `@/components/excel-to-html`
- `@/components/layout-recognize`
- `@/components/max-token-number`
- `@/components/page-rank`
- `@/components/parse-configuration/graph-rag-items`
- `@/components/parse-configuration`
- `antd`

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/naive.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/configuration/naive.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [naive.tsx_kw.md](./naive.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.412715*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
