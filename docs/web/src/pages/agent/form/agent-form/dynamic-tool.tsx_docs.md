# Documentation: dynamic-tool.tsx

**Path**: `web/src/pages/agent/form/agent-form/dynamic-tool.tsx`  
**Lines**: 64  
**Size**: 1725 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { BlockButton, Button } from '@/components/ui/button';
import {
  FormControl,
  FormField,
  FormItem,
  FormMessage,
} from '@/components/ui/form';
import { X } from 'lucide-react';
import { memo } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { PromptEditor } from '../components/prompt-editor';

const DynamicTool = () => {
  const form = useFormContext();
  const name = 'tools';

  const { fields, append, remove } = useFieldArray({
    name: name,
    control: form.control,
  });

  return (
    <FormItem>
      <div className="space-y-4">
        {fields.map((field, index) => (
          <div key={field.id} className="flex">
            <div className="space-y-2 flex-1">
              <FormField
                control={form.control}
                name={`${name}.${index}.component_name`}
                render={({ field }) => (
                  <FormItem className="flex-1">
                    <FormControl>
                      <section>
                        <PromptEditor
                          {...field}
                          showToolbar={false}
                        ></PromptEditor>
                      </section>
                    </FormControl>
                  </FormItem>
                )}
              />
            </div>
            <Button
              type="button"
              variant={'ghost'}
              onClick={() => remove(index)}
            >
              <X />
            </Button>
          </div>
        ))}
      </div>
      <FormMessage />
      <BlockButton onClick={() => append({ component_name: '' })}>
        Add
      </BlockButton>
    </FormItem>
  );
};

export default memo(DynamicTool);

```

## Overview

**Imports** (6 total):
```typescript
import { BlockButton, Button } from '@/components/ui/button';
import {
import { X } from 'lucide-react';
import { memo } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { PromptEditor } from '../components/prompt-editor';
```

**Functions/Constants** (3): DynamicTool, form, name


## Detailed Component Walkthrough

### `DynamicTool`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/button, lucide-react, react, react-hook-form
**Relative Imports** (1): ../components/prompt-editor

**Related Files in `web/src/pages/agent/form/agent-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_dynamic-tool.tsx`, `dynamic-tool_test.tsx`