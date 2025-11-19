# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/components/edit-tag/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,395 bytes (3.32 KB)
- **Lines**: 120
- **Words**: 286
- **Characters**: 3,395
- **Last Modified**: 2025-11-19T02:13:24.403584
- **Extension**: `.tsx`

## Original Source

```tsx
import { PlusOutlined } from '@ant-design/icons';
import React, { useEffect, useRef, useState } from 'react';

import { X } from 'lucide-react';
import { Button } from '../ui/button';
import {
  HoverCard,
  HoverCardContent,
  HoverCardTrigger,
} from '../ui/hover-card';
import { Input } from '../ui/input';
interface EditTagsProps {
  value?: string[];
  onChange?: (tags: string[]) => void;
}

const EditTag = React.forwardRef<HTMLDivElement, EditTagsProps>(
  ({ value = [], onChange }: EditTagsProps) => {
    const [inputVisible, setInputVisible] = useState(false);
    const [inputValue, setInputValue] = useState('');
    const inputRef = useRef<HTMLInputElement>(null);

    useEffect(() => {
      if (inputVisible) {
        inputRef.current?.focus();
      }
    }, [inputVisible]);

    const handleClose = (removedTag: string) => {
      const newTags = value?.filter((tag) => tag !== removedTag);
      onChange?.(newTags ?? []);
    };

    const showInput = () => {
      setInputVisible(true);
    };

    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
      setInputValue(e.target.value);
    };

    const handleInputConfirm = () => {
      if (inputValue && value) {
        const newTags = inputValue
          .split(';')
          .map((tag) => tag.trim())
          .filter((tag) => tag && !value.includes(tag));
        onChange?.([...value, ...newTags]);
      }
      setInputVisible(false);
      setInputValue('');
    };

    const forMap = (tag: string) => {
      return (
        <HoverCard key={tag}>
          <HoverCardContent side="top">{tag}</HoverCardContent>
          <HoverCardTrigger asChild>
            <div className="w-fit flex items-center justify-center gap-2 border-dashed border px-2 py-1 rounded-sm bg-bg-card">
              <div className="flex gap-2 items-center">
                <div className="max-w-80 overflow-hidden text-ellipsis">
                  {tag}
                </div>
                <X
                  className="w-4 h-4 text-muted-foreground hover:text-primary"
                  onClick={(e) => {
                    e.preventDefault();
                    handleClose(tag);
                  }}
                />
              </div>
            </div>
          </HoverCardTrigger>
        </HoverCard>
      );
    };

    const tagChild = value?.map(forMap);

    const tagPlusStyle: React.CSSProperties = {
      borderStyle: 'dashed',
    };

    return (
      <div>
        {inputVisible && (
          <Input
            ref={inputRef}
            type="text"
            className="h-8 bg-bg-card mb-1"
            value={inputValue}
            onChange={handleInputChange}
            onBlur={handleInputConfirm}
            onKeyDown={(e) => {
              if (e?.key === 'Enter') {
                handleInputConfirm();
              }
            }}
          />
        )}
        <div className="flex gap-2 py-1">
          {Array.isArray(tagChild) && tagChild.length > 0 && <>{tagChild}</>}
          {!inputVisible && (
            <Button
              variant="dashed"
              className="w-fit flex items-center justify-center gap-2 bg-bg-card"
              onClick={showInput}
              style={tagPlusStyle}
            >
              <PlusOutlined />
            </Button>
          )}
        </div>
      </div>
    );
  },
);

export default EditTag;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/edit-tag/index.tsx`.

Contains 0 class(es) and approximately 5 function(s).

## Structure Analysis

**Exports** (1): EditTag
**Imports** (5): @ant-design/icons, react, lucide-react, ../ui/button, ../ui/input

## Detailed Component Breakdown

### Component/Function: `EditTag`


## Dependencies & Imports

- `../ui/button`
- `../ui/input`
- `@ant-design/icons`
- `lucide-react`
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

- Potential test files: `web/src/components/edit-tag/index.tsx`, `web/src/components/edit-tag/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.990617*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
