# File Documentation: interface.ts

## File Metadata
- **Path**: `web/src/pages/dataflow-result/components/parse-editer/interface.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,869 bytes (1.83 KB)
- **Lines**: 69
- **Words**: 171
- **Characters**: 1,869
- **Last Modified**: 2025-11-19T02:13:24.722587
- **Extension**: `.ts`

## Original Source

```typescript
import { CheckedState } from '@radix-ui/react-checkbox';
import { ChunkTextMode } from '../../constant';
import { ComponentParams, IChunk } from '../../interface';
import { parserKeyMap } from './json-parser';

export interface FormatPreserveEditorProps {
  initialValue: {
    key: keyof typeof parserKeyMap | 'text' | 'html';
    type: string;
    value: Array<{ [key: string]: string }>;
    params: ComponentParams;
  };
  onSave: (value: any) => void;
  className?: string;
  isSelect?: boolean;
  isDelete?: boolean;
  isChunck?: boolean;
  handleCheckboxClick?: (id: string | number, checked: boolean) => void;
  selectedChunkIds?: string[];
  textMode?: ChunkTextMode;
  clickChunk: (chunk: IChunk) => void;
  isReadonly: boolean;
}

export type IJsonContainerProps = {
  initialValue: {
    key: keyof typeof parserKeyMap;
    type: string;
    value: {
      [key: string]: string;
    }[];
    params: ComponentParams;
  };
  isChunck?: boolean;
  handleCheck: (e: CheckedState, index: number) => void;
  selectedChunkIds: string[] | undefined;
  unescapeNewlines: (text: string) => string;
  escapeNewlines: (text: string) => string;
  onSave: (data: {
    value: {
      text: string;
    }[];
    key: string;
    type: string;
  }) => void;
  className?: string;
  textMode?: ChunkTextMode;
  clickChunk: (chunk: IChunk) => void;
  isReadonly: boolean;
};

export type IObjContainerProps = {
  initialValue: {
    key: string;
    type: string;
    value: string;
    params: ComponentParams;
  };
  isChunck?: boolean;
  handleCheck: (e: CheckedState, index: number) => void;
  unescapeNewlines: (text: string) => string;
  escapeNewlines: (text: string) => string;
  onSave: (data: { value: string; key: string; type: string }) => void;
  className?: string;
  textMode?: ChunkTextMode;
  clickChunk: (chunk: IChunk) => void;
  isReadonly: boolean;
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataflow-result/components/parse-editer/interface.ts`.

## Structure Analysis

**Exports** (3): interface, type, type
**Imports** (4): @radix-ui/react-checkbox, ../../constant, ../../interface, ./json-parser

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../constant`
- `../../interface`
- `./json-parser`
- `@radix-ui/react-checkbox`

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

- Potential test files: `web/src/pages/dataflow-result/components/parse-editer/interface.ts`, `web/src/pages/dataflow-result/components/parse-editer/interface.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [interface.ts_kw.md](./interface.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.165843*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
