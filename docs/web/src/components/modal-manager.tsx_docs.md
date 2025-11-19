# Documentation: modal-manager.tsx

**Path**: `web/src/components/modal-manager.tsx`  
**Lines**: 26  
**Size**: 533 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (1 total):
```typescript
import { useState } from 'react';
```

**Interfaces** (2): IModalManagerChildrenProps, IProps

**Functions/Constants** (3): ModalManager, showModal, hideModal


## Detailed Component Walkthrough

### `ModalManager`
**Type**: Function/Component
**Parameters**: `{ children }: IProps`

### `showModal`
**Type**: Function/Component

### `hideModal`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): react

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_modal-manager.tsx`, `modal-manager_test.tsx`