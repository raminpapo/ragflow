# File Documentation: chunk-method-form.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-setting/chunk-method-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,500 bytes (2.44 KB)
- **Lines**: 65
- **Words**: 189
- **Characters**: 2,500
- **Last Modified**: 2025-11-19T02:13:24.729588
- **Extension**: `.tsx`

## Original Source

```tsx
import { useFormContext, useWatch } from 'react-hook-form';

import { DocumentParserType } from '@/constants/knowledge';
import { useMemo } from 'react';
import { AudioConfiguration } from './configuration/audio';
import { BookConfiguration } from './configuration/book';
import { EmailConfiguration } from './configuration/email';
import { KnowledgeGraphConfiguration } from './configuration/knowledge-graph';
import { LawsConfiguration } from './configuration/laws';
import { ManualConfiguration } from './configuration/manual';
import { NaiveConfiguration } from './configuration/naive';
import { OneConfiguration } from './configuration/one';
import { PaperConfiguration } from './configuration/paper';
import { PictureConfiguration } from './configuration/picture';
import { PresentationConfiguration } from './configuration/presentation';
import { QAConfiguration } from './configuration/qa';
import { ResumeConfiguration } from './configuration/resume';
import { TableConfiguration } from './configuration/table';
import { TagConfiguration } from './configuration/tag';

const ConfigurationComponentMap = {
  [DocumentParserType.Naive]: NaiveConfiguration,
  [DocumentParserType.Qa]: QAConfiguration,
  [DocumentParserType.Resume]: ResumeConfiguration,
  [DocumentParserType.Manual]: ManualConfiguration,
  [DocumentParserType.Table]: TableConfiguration,
  [DocumentParserType.Paper]: PaperConfiguration,
  [DocumentParserType.Book]: BookConfiguration,
  [DocumentParserType.Laws]: LawsConfiguration,
  [DocumentParserType.Presentation]: PresentationConfiguration,
  [DocumentParserType.Picture]: PictureConfiguration,
  [DocumentParserType.One]: OneConfiguration,
  [DocumentParserType.Audio]: AudioConfiguration,
  [DocumentParserType.Email]: EmailConfiguration,
  [DocumentParserType.Tag]: TagConfiguration,
  [DocumentParserType.KnowledgeGraph]: KnowledgeGraphConfiguration,
};

function EmptyComponent() {
  return <div></div>;
}

export function ChunkMethodForm() {
  const form = useFormContext();

  const finalParserId: DocumentParserType = useWatch({
    control: form.control,
    name: 'parser_id',
  });

  const ConfigurationComponent = useMemo(() => {
    return finalParserId
      ? ConfigurationComponentMap[finalParserId]
      : EmptyComponent;
  }, [finalParserId]);

  return (
    <section className="h-full flex flex-col">
      <div className="overflow-auto flex-1 min-h-0">
        <ConfigurationComponent></ConfigurationComponent>
      </div>
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset-setting/chunk-method-form.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): ChunkMethodForm
**Imports** (18): react-hook-form, @/constants/knowledge, react, ./configuration/audio, ./configuration/book, ./configuration/email, ./configuration/knowledge-graph, ./configuration/laws, ./configuration/manual, ./configuration/naive, ./configuration/one, ./configuration/paper, ./configuration/picture, ./configuration/presentation, ./configuration/qa, ./configuration/resume, ./configuration/table, ./configuration/tag

## Detailed Component Breakdown

### Component/Function: `ConfigurationComponentMap`

### Component/Function: `EmptyComponent`

### Component/Function: `ChunkMethodForm`

### Component/Function: `ConfigurationComponent`


## Dependencies & Imports

- `./configuration/audio`
- `./configuration/book`
- `./configuration/email`
- `./configuration/knowledge-graph`
- `./configuration/laws`
- `./configuration/manual`
- `./configuration/naive`
- `./configuration/one`
- `./configuration/paper`
- `./configuration/picture`
- `./configuration/presentation`
- `./configuration/qa`
- `./configuration/resume`
- `./configuration/table`
- `./configuration/tag`
- `@/constants/knowledge`
- `react-hook-form`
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

- Potential test files: `web/src/pages/dataset/dataset-setting/chunk-method-form.tsx`, `web/src/pages/dataset/dataset-setting/chunk-method-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

21 keywords identified. See [chunk-method-form.tsx_kw.md](./chunk-method-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.246424*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
