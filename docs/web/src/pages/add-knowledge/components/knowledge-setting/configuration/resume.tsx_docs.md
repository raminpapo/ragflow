# Documentation: resume.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/resume.tsx`  
**Lines**: 17  
**Size**: 378 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import PageRank from '@/components/page-rank';
import { TagItems } from '../tag-item';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';

export function ResumeConfiguration() {
  return (
    <>
      <EmbeddingModelItem></EmbeddingModelItem>
      <ChunkMethodItem></ChunkMethodItem>

      <PageRank></PageRank>

      <TagItems></TagItems>
    </>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import PageRank from '@/components/page-rank';
import { TagItems } from '../tag-item';
import { ChunkMethodItem, EmbeddingModelItem } from './common-item';
```

**Functions/Constants** (1): ResumeConfiguration


## Detailed Component Walkthrough

### `ResumeConfiguration`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): @/components/page-rank
**Relative Imports** (2): ../tag-item, ./common-item

**Related Files in `web/src/pages/add-knowledge/components/knowledge-setting/configuration/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_resume.tsx`, `resume_test.tsx`