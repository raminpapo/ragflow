# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/tool-form/mcp-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,342 bytes (3.26 KB)
- **Lines**: 104
- **Words**: 252
- **Characters**: 3,342
- **Last Modified**: 2025-11-19T02:13:24.643586
- **Extension**: `.tsx`

## Original Source

```tsx
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { Checkbox } from '@/components/ui/checkbox';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormMessage,
} from '@/components/ui/form';
import { useGetMcpServer } from '@/hooks/use-mcp-request';
import useGraphStore from '@/pages/agent/store';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo } from 'react';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { MCPCard } from './mcp-card';
import { useValues } from './use-values';
import { useWatchFormChange } from './use-watch-change';

const FormSchema = z.object({
  items: z.array(z.string()),
});

function MCPForm() {
  const clickedToolId = useGraphStore((state) => state.clickedToolId);
  const values = useValues();
  const form = useForm({
    defaultValues: values,
    resolver: zodResolver(FormSchema),
  });
  const { data } = useGetMcpServer(clickedToolId);

  useWatchFormChange(form);

  return (
    <Form {...form}>
      <form
        className="space-y-6 p-4"
        onSubmit={(e) => {
          e.preventDefault();
        }}
      >
        <Card className="bg-background-highlight p-5">
          <CardHeader className="p-0 pb-3">
            <div>{data.name}</div>
          </CardHeader>
          <CardContent className="p-0 text-sm">
            <span className="pr-2"> URL:</span>
            <a href={data.url} className="text-accent-primary">
              {data.url}
            </a>
          </CardContent>
        </Card>
        <FormField
          control={form.control}
          name="items"
          render={() => (
            <FormItem className="space-y-2">
              {Object.entries(data.variables?.tools || {}).map(
                ([name, mcp]) => (
                  <FormField
                    key={name}
                    control={form.control}
                    name="items"
                    render={({ field }) => {
                      return (
                        <FormItem
                          key={name}
                          className="flex flex-row items-center gap-2"
                        >
                          <FormControl>
                            <MCPCard key={name} data={{ ...mcp, name }}>
                              <Checkbox
                                className="translate-y-0.5"
                                checked={field.value?.includes(name)}
                                onCheckedChange={(checked) => {
                                  return checked
                                    ? field.onChange([...field.value, name])
                                    : field.onChange(
                                        field.value?.filter(
                                          (value) => value !== name,
                                        ),
                                      );
                                }}
                              />
                            </MCPCard>
                          </FormControl>
                        </FormItem>
                      );
                    }}
                  />
                ),
              )}
              <FormMessage />
            </FormItem>
          )}
        />
      </form>
    </Form>
  );
}

export default memo(MCPForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/tool-form/mcp-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (11): @/components/ui/card, @/components/ui/checkbox, @/hooks/use-mcp-request, @/pages/agent/store, @hookform/resolvers/zod, react, react-hook-form, zod, ./mcp-card, ./use-values, ./use-watch-change

## Detailed Component Breakdown

### Component/Function: `FormSchema`

### Component/Function: `MCPForm`


## Dependencies & Imports

- `./mcp-card`
- `./use-values`
- `./use-watch-change`
- `@/components/ui/card`
- `@/components/ui/checkbox`
- `@/hooks/use-mcp-request`
- `@/pages/agent/store`
- `@hookform/resolvers/zod`
- `react-hook-form`
- `react`
- `zod`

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

- Potential test files: `web/src/pages/agent/form/tool-form/mcp-form/index.tsx`, `web/src/pages/agent/form/tool-form/mcp-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.363462*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
