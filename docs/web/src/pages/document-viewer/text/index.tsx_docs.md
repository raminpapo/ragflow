# Documentation: index.tsx

**Path**: `web/src/pages/document-viewer/text/index.tsx`  
**Lines**: 33  
**Size**: 782 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import React, { useEffect, useState } from 'react';
import FileError from '../file-error';

interface TxtProps {
  filePath: string;
}

const Md: React.FC<TxtProps> = ({ filePath }) => {
  const [content, setContent] = useState<string>('');
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setError(null);
    fetch(filePath)
      .then((res) => {
        if (!res.ok) throw new Error('Failed to fetch text file');
        return res.text();
      })
      .then((text) => setContent(text))
      .catch((err) => setError(err.message));
  }, [filePath]);

  if (error) return <FileError>{error}</FileError>;

  return (
    <div style={{ padding: 24, height: '100vh', overflow: 'scroll' }}>
      {content}
    </div>
  );
};

export default Md;

```

## Overview

**Imports** (2 total):
```typescript
import React, { useEffect, useState } from 'react';
import FileError from '../file-error';
```

**Interfaces** (1): TxtProps

**React Components** (1): Md

**Functions/Constants** (1): Md


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): react
**Relative Imports** (1): ../file-error

**Related Files in `web/src/pages/document-viewer/text/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`