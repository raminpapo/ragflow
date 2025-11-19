# File Documentation: modal-manager.tsx

## File Metadata
- **Path**: `web/src/components/modal-manager.tsx`
- **Type**: TypeScript React Component
- **Size**: 533 bytes (0.52 KB)
- **Lines**: 26
- **Words**: 45
- **Characters**: 533
- **Last Modified**: 2025-11-19T02:13:24.444584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useState } from 'react';

export interface IModalManagerChildrenProps {
  showModal(): void;
  hideModal(): void;
  visible: boolean;
}
interface IProps {
  children: (props: IModalManagerChildrenProps) => React.ReactNode;
}

const ModalManager = ({ children }: IProps) => {
  const [visible, setVisible] = useState(false);

  const showModal = () => {
    setVisible(true);
  };
  const hideModal = () => {
    setVisible(false);
  };

  return children({ visible, showModal, hideModal });
};

export default ModalManager;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/modal-manager.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (2): interface, ModalManager
**Imports** (1): react

## Detailed Component Breakdown

### Component/Function: `ModalManager`


## Dependencies & Imports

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

- Potential test files: `web/src/components/modal-manager.tsx`, `web/src/components/modal-manager.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [modal-manager.tsx_kw.md](./modal-manager.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.321203*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
