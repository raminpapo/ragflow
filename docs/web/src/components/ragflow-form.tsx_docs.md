# Documentation: ragflow-form.tsx

**Path**: `web/src/components/ragflow-form.tsx`  
**Lines**: 69  
**Size**: 1597 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { cn } from '@/lib/utils';
import { ReactNode, cloneElement, isValidElement } from 'react';
import { ControllerRenderProps, useFormContext } from 'react-hook-form';

type RAGFlowFormItemProps = {
  name: string;
  label?: ReactNode;
  tooltip?: ReactNode;
  children: ReactNode | ((field: ControllerRenderProps) => ReactNode);
  horizontal?: boolean;
  required?: boolean;
  labelClassName?: string;
  className?: string;
};

export function RAGFlowFormItem({
  name,
  label,
  tooltip,
  children,
  horizontal = false,
  required = false,
  labelClassName,
  className,
}: RAGFlowFormItemProps) {
  const form = useFormContext();
  return (
    <FormField
      control={form.control}
      name={name}
      render={({ field }) => (
        <FormItem
          className={cn(
            {
              'flex items-center w-full': horizontal,
            },
            className,
          )}
        >
          {label && (
            <FormLabel
              required={required}
              tooltip={tooltip}
              className={cn({ 'w-1/4': horizontal }, labelClassName)}
            >
              {label}
            </FormLabel>
          )}
          <FormControl>
            {typeof children === 'function'
              ? children(field)
              : isValidElement(children)
                ? cloneElement(children, { ...field })
                : children}
          </FormControl>
          <FormMessage />
        </FormItem>
      )}
    />
  );
}

```

## Overview

**Imports** (4 total):
```typescript
import {
import { cn } from '@/lib/utils';
import { ReactNode, cloneElement, isValidElement } from 'react';
import { ControllerRenderProps, useFormContext } from 'react-hook-form';
```

**Type Definitions** (1): RAGFlowFormItemProps

**Functions/Constants** (2): RAGFlowFormItem, form


## Detailed Component Walkthrough

### `RAGFlowFormItem`
**Type**: Function/Component
**Parameters**: `{
  name,
  label,
  tooltip,
  children,
  horizontal = false,
  required = false,
  labelClassName,
  className,
}: RAGFlowFormItemProps`


## Dependencies and Relationships

**External Dependencies** (3): @/lib/utils, react, react-hook-form

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_ragflow-form.tsx`, `ragflow-form_test.tsx`