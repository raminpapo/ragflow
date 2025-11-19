# Documentation: index.tsx

**Path**: `web/src/pages/chunk/chunk-result/index.tsx`  
**Lines**: 14  
**Size**: 359 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import ChunkedResultPanel from '../chunked-result-panel';
import ParsedResultPanel from '../parsed-result-panel';

export default function ChunkResult() {
  return (
    <section className="flex">
      <ParsedResultPanel></ParsedResultPanel>
      <div className="flex-1">
        <ChunkedResultPanel></ChunkedResultPanel>
      </div>
    </section>
  );
}

```

## Overview

**Imports** (2 total):
```typescript
import ChunkedResultPanel from '../chunked-result-panel';
import ParsedResultPanel from '../parsed-result-panel';
```

**Functions/Constants** (1): ChunkResult


## Detailed Component Walkthrough

### `ChunkResult`
**Type**: Function/Component


## Dependencies and Relationships

**Relative Imports** (2): ../chunked-result-panel, ../parsed-result-panel

**Related Files in `web/src/pages/chunk/chunk-result/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`