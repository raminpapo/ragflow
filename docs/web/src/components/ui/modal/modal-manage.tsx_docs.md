# File Documentation: modal-manage.tsx

## File Metadata
- **Path**: `web/src/components/ui/modal/modal-manage.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,418 bytes (2.36 KB)
- **Lines**: 103
- **Words**: 200
- **Characters**: 2,418
- **Last Modified**: 2025-11-19T02:13:24.472584
- **Extension**: `.tsx`

## Original Source

```tsx
import { ReactNode, useEffect, useState } from 'react';
import { createPortal } from 'react-dom';
import { createRoot } from 'react-dom/client';
import { Modal, ModalProps } from './modal';

type PortalModalProps = Omit<ModalProps, 'open' | 'onOpenChange'> & {
  visible: boolean;
  onVisibleChange: (visible: boolean) => void;
  container?: HTMLElement;
  children: ReactNode;
  [key: string]: any;
};

const PortalModal = ({
  visible,
  onVisibleChange,
  container,
  children,
  ...restProps
}: PortalModalProps) => {
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
    return () => setMounted(false);
  }, []);

  if (!mounted || !visible) return null;
  console.log('PortalModal:', visible);
  return createPortal(
    <Modal open={visible} onOpenChange={onVisibleChange} {...restProps}>
      {children}
    </Modal>,
    container || document.body,
  );
};

export const createPortalModal = () => {
  let container = document.createElement('div');
  document.body.appendChild(container);

  let currentProps: any = {};
  let isVisible = false;
  let root: ReturnType<typeof createRoot> | null = null;

  root = createRoot(container);
  const destroy = () => {
    if (root && container) {
      root.unmount();
      if (container.parentNode) {
        container.parentNode.removeChild(container);
      }
      root = null;
    }
    isVisible = false;
    currentProps = {};
  };
  const render = () => {
    const { onVisibleChange, ...props } = currentProps;
    const modalParam = {
      visible: isVisible,

      onVisibleChange: (visible: boolean) => {
        isVisible = visible;
        if (onVisibleChange) {
          onVisibleChange(visible);
        }

        if (!visible) {
          render();
        }
      },
      ...props,
    };
    root?.render(isVisible ? <PortalModal {...modalParam} /> : null);
  };

  const show = (props: PortalModalProps) => {
    if (!container) {
      container = document.createElement('div');
      document.body.appendChild(container);
    }
    if (!root) {
      root = createRoot(container);
    }
    currentProps = { ...currentProps, ...props };
    isVisible = true;
    render();
  };

  const hide = () => {
    isVisible = false;
    render();
  };

  const update = (props = {}) => {
    currentProps = { ...currentProps, ...props };
    render();
  };

  return { show, hide, update, destroy };
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/ui/modal/modal-manage.tsx`.

Contains 0 class(es) and approximately 7 function(s).

## Structure Analysis

**Exports** (1): createPortalModal
**Imports** (4): react, react-dom, react-dom/client, ./modal

## Detailed Component Breakdown

### Component/Function: `PortalModal`


## Dependencies & Imports

- `./modal`
- `react-dom/client`
- `react-dom`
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

- Potential test files: `web/src/components/ui/modal/modal-manage.tsx`, `web/src/components/ui/modal/modal-manage.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [modal-manage.tsx_kw.md](./modal-manage.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.625905*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
