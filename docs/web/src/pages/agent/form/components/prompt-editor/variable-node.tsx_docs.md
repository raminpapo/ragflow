# File Documentation: variable-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/components/prompt-editor/variable-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,975 bytes (1.93 KB)
- **Lines**: 90
- **Words**: 199
- **Characters**: 1,975
- **Last Modified**: 2025-11-19T02:13:24.604586
- **Extension**: `.tsx`

## Original Source

```tsx
import { DecoratorNode, LexicalNode, NodeKey } from 'lexical';
import { ReactNode } from 'react';

export class VariableNode extends DecoratorNode<ReactNode> {
  __value: string;
  __label: string;
  key?: NodeKey;
  __parentLabel?: string | ReactNode;
  __icon?: ReactNode;

  static getType(): string {
    return 'variable';
  }

  static clone(node: VariableNode): VariableNode {
    return new VariableNode(
      node.__value,
      node.__label,
      node.__key,
      node.__parentLabel,
      node.__icon,
    );
  }

  constructor(
    value: string,
    label: string,
    key?: NodeKey,
    parent?: string | ReactNode,
    icon?: ReactNode,
  ) {
    super(key);
    this.__value = value;
    this.__label = label;
    this.__parentLabel = parent;
    this.__icon = icon;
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
      <div className="text-accent-primary">{this.__label}</div>
    );
    if (this.__parentLabel) {
      content = (
        <div className="flex items-center gap-1 text-text-primary ">
          <div>{this.__icon}</div>
          <div>{this.__parentLabel}</div>
          <div className="text-text-disabled mr-1">/</div>
          {content}
        </div>
      );
    }
    return (
      <div className="bg-accent-primary-5 text-sm inline-flex items-center rounded-md px-2 py-1">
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
  parentLabel: string | ReactNode,
  icon?: ReactNode,
): VariableNode {
  return new VariableNode(value, label, undefined, parentLabel, icon);
}

export function $isVariableNode(
  node: LexicalNode | null | undefined,
): node is VariableNode {
  return node instanceof VariableNode;
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/components/prompt-editor/variable-node.tsx`.

Contains 1 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): VariableNode, $createVariableNode, $isVariableNode
**Imports** (2): lexical, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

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

- Potential test files: `web/src/pages/agent/form/components/prompt-editor/variable-node.tsx`, `web/src/pages/agent/form/components/prompt-editor/variable-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [variable-node.tsx_kw.md](./variable-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.051584*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
