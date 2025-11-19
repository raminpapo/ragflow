# File Documentation: variable-node.tsx

## File Metadata
- **Path**: `web/src/components/prompt-editor/variable-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,601 bytes (1.56 KB)
- **Lines**: 71
- **Words**: 169
- **Characters**: 1,601
- **Last Modified**: 2025-11-19T02:13:24.458584
- **Extension**: `.tsx`

## Original Source

```tsx
import i18n from '@/locales/config';
import { BeginId } from '@/pages/agent/constant';
import { DecoratorNode, LexicalNode, NodeKey } from 'lexical';
import { ReactNode } from 'react';
const prefix = BeginId + '@';

export class VariableNode extends DecoratorNode<ReactNode> {
  __value: string;
  __label: string;

  static getType(): string {
    return 'variable';
  }

  static clone(node: VariableNode): VariableNode {
    return new VariableNode(node.__value, node.__label, node.__key);
  }

  constructor(value: string, label: string, key?: NodeKey) {
    super(key);
    this.__value = value;
    this.__label = label;
  }

  createDOM(): HTMLElement {
    const dom = document.createElement('span');
    dom.className = 'mr-1';

    return dom;
  }

  updateDOM(): false {
    return false;
  }

  decorate(): ReactNode {
    let content: ReactNode = (
      <span className="text-blue-600">{this.__label}</span>
    );
    if (this.__value.startsWith(prefix)) {
      content = (
        <div>
          <span>{i18n.t(`flow.begin`)}</span> / {content}
        </div>
      );
    }
    return (
      <div className="bg-gray-200 dark:bg-gray-400 text-primary inline-flex items-center rounded-md px-2 py-0">
        {content}
      </div>
    );
  }

  getTextContent(): string {
    return `{${this.__value}}`;
  }
}

export function $createVariableNode(
  value: string,
  label: string,
): VariableNode {
  return new VariableNode(value, label);
}

export function $isVariableNode(
  node: LexicalNode | null | undefined,
): node is VariableNode {
  return node instanceof VariableNode;
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/prompt-editor/variable-node.tsx`.

Contains 1 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): VariableNode, $createVariableNode, $isVariableNode
**Imports** (4): @/locales/config, @/pages/agent/constant, lexical, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/locales/config`
- `@/pages/agent/constant`
- `lexical`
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

- Potential test files: `web/src/components/prompt-editor/variable-node.tsx`, `web/src/components/prompt-editor/variable-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [variable-node.tsx_kw.md](./variable-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.454618*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
