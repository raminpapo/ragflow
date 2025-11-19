# File Documentation: card.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/card.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,471 bytes (2.41 KB)
- **Lines**: 88
- **Words**: 229
- **Characters**: 2,471
- **Last Modified**: 2025-11-19T02:13:24.565586
- **Extension**: `.tsx`

## Original Source

```tsx
import LLMLabel from '@/components/llm-select/llm-label';
import { Button } from '@/components/ui/button';
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select';
import { cn } from '@/lib/utils';
import { PropsWithChildren } from 'react';

export function CardWithForm() {
  return (
    <Card className="w-[350px]">
      <CardHeader>
        <CardTitle>Create project</CardTitle>
        <CardDescription>Deploy your new project in one-click.</CardDescription>
      </CardHeader>
      <CardContent>
        <form>
          <div className="grid w-full items-center gap-4">
            <div className="flex flex-col space-y-1.5">
              <Label htmlFor="name">Name</Label>
              <Input id="name" placeholder="Name of your project" />
            </div>
            <div className="flex flex-col space-y-1.5">
              <Label htmlFor="framework">Framework</Label>
              <Select>
                <SelectTrigger id="framework">
                  <SelectValue placeholder="Select" />
                </SelectTrigger>
                <SelectContent position="popper">
                  <SelectItem value="next">Next.js</SelectItem>
                  <SelectItem value="sveltekit">SvelteKit</SelectItem>
                  <SelectItem value="astro">Astro</SelectItem>
                  <SelectItem value="nuxt">Nuxt.js</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>
        </form>
      </CardContent>
      <CardFooter className="flex justify-between">
        <Button variant="outline">Cancel</Button>
        <Button>Deploy</Button>
      </CardFooter>
    </Card>
  );
}

type LabelCardProps = {
  className?: string;
} & PropsWithChildren &
  React.HTMLAttributes<HTMLElement>;

export function LabelCard({ children, className, ...props }: LabelCardProps) {
  return (
    <div
      className={cn(
        'bg-bg-card rounded-sm p-1 text-text-secondary text-xs',
        className,
      )}
      {...props}
    >
      {children}
    </div>
  );
}

export function LLMLabelCard({ llmId }: { llmId?: string }) {
  return (
    <LabelCard>
      <LLMLabel value={llmId}></LLMLabel>
    </LabelCard>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/card.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): CardWithForm, LabelCard, LLMLabelCard
**Imports** (6): @/components/llm-select/llm-label, @/components/ui/button, @/components/ui/input, @/components/ui/label, @/lib/utils, react

## Detailed Component Breakdown

### Component/Function: `CardWithForm`

### Component/Function: `LabelCard`

### Component/Function: `LLMLabelCard`


## Dependencies & Imports

- `@/components/llm-select/llm-label`
- `@/components/ui/button`
- `@/components/ui/input`
- `@/components/ui/label`
- `@/lib/utils`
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

- Potential test files: `web/src/pages/agent/canvas/node/card.tsx`, `web/src/pages/agent/canvas/node/card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [card.tsx_kw.md](./card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.646224*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
