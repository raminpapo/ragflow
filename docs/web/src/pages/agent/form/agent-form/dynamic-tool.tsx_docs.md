# File Documentation: dynamic-tool.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/dynamic-tool.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,725 bytes (1.68 KB)
- **Lines**: 64
- **Words**: 129
- **Characters**: 1,725
- **Last Modified**: 2025-11-19T02:13:24.586586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/agent-form/dynamic-tool.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (5): @/components/ui/button, lucide-react, react, react-hook-form, ../components/prompt-editor

## Detailed Component Breakdown

### Component/Function: `DynamicTool`


## Dependencies & Imports

- `../components/prompt-editor`
- `@/components/ui/button`
- `lucide-react`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/form/agent-form/dynamic-tool.tsx`, `web/src/pages/agent/form/agent-form/dynamic-tool.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [dynamic-tool.tsx_kw.md](./dynamic-tool.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.873285*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
