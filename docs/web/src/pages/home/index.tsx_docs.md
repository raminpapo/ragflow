# Documentation: index.tsx

**Path**: `web/src/pages/home/index.tsx`  
**Lines**: 18  
**Size**: 405 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { Applications } from './applications';
import { NextBanner } from './banner';
import { Datasets } from './datasets';

const Home = () => {
  return (
    <section>
      <NextBanner></NextBanner>
      <section className="h-[calc(100dvh-260px)] overflow-auto px-10">
        <Datasets></Datasets>
        <Applications></Applications>
      </section>
    </section>
  );
};

export default Home;

```

## Overview

**Imports** (3 total):
```typescript
import { Applications } from './applications';
import { NextBanner } from './banner';
import { Datasets } from './datasets';
```

**Functions/Constants** (1): Home


## Detailed Component Walkthrough

### `Home`
**Type**: Function/Component


## Dependencies and Relationships

**Relative Imports** (3): ./applications, ./banner, ./datasets

**Related Files in `web/src/pages/home/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`