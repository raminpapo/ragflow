# Documentation: index.tsx

**Path**: `web/src/pages/document-viewer/md/index.tsx`  
**Lines**: 35  
**Size**: 923 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import React, { useEffect, useState } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import FileError from '../file-error';

interface MdProps {
  filePath: string;
}

const Md: React.FC<MdProps> = ({ filePath }) => {
  const [content, setContent] = useState<string>('');
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setError(null);
    fetch(filePath)
      .then((res) => {
        if (!res.ok) throw new Error('Failed to fetch markdown file');
        return res.text();
      })
      .then((text) => setContent(text))
      .catch((err) => setError(err.message));
  }, [filePath]);

  if (error) return <FileError>{error}</FileError>;

  return (
    <div style={{ padding: 24, height: '100vh', overflow: 'scroll' }}>
      <ReactMarkdown remarkPlugins={[remarkGfm]}>{content}</ReactMarkdown>
    </div>
  );
};

export default Md;

```

## Overview

**Imports** (4 total):
```typescript
import React, { useEffect, useState } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import FileError from '../file-error';
```

**Interfaces** (1): MdProps

**React Components** (1): Md

**Functions/Constants** (1): Md


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (3): react, react-markdown, remark-gfm
**Relative Imports** (1): ../file-error

**Related Files in `web/src/pages/document-viewer/md/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`