# File Documentation: pricing-card.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/plan/pricing-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,473 bytes (2.42 KB)
- **Lines**: 87
- **Words**: 250
- **Characters**: 2,473
- **Last Modified**: 2025-11-19T02:13:24.803588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { cn } from '@/lib/utils';
import { Mail, Zap } from 'lucide-react';

interface PricingFeature {
  name: string;
  value: string;
  tooltip?: string;
}

interface PricingCardProps {
  title: string;
  price: string;
  description: string;
  features: PricingFeature[];
  buttonText: string;
  buttonVariant?: 'default' | 'outline' | 'secondary';
  badge?: string;
  isPro?: boolean;
  isEnterprise?: boolean;
}

export function PricingCard({
  title,
  price,
  description,
  features,
  buttonText,
  isPro,
  isEnterprise,
}: PricingCardProps) {
  const isFree = title === 'Free';

  return (
    <Card className="flex flex-col bg-colors-background-neutral-weak divide-y divide-colors-outline-neutral-strong p-4">
      <CardHeader className=" justify-between p-0 pb-3 h-52">
        <section>
          <div className="flex items-center justify-between mb-2">
            <Badge className="text-xs">
              {isPro && <Zap className="mr-2 h-4 w-4" />}
              {isEnterprise && <Mail className="mr-2 h-4 w-4" />}
              {title}
            </Badge>
          </div>
          <p className="text-sm text-colors-text-neutral-standard">
            {description}
          </p>
        </section>
        <section>
          <div className="flex items-baseline text-3xl font-bold pb-3">
            {price}
            {price !== 'Customed' && (
              <span className="text-sm font-normal">/mo</span>
            )}
          </div>
          <Button
            className={cn('w-full', {
              'bg-colors-text-core-standard': !isFree,
            })}
            size={'sm'}
          >
            {isPro && <Zap className="mr-2 h-4 w-4" />}
            {isEnterprise && <Mail />}
            {buttonText}
          </Button>
        </section>
      </CardHeader>
      <CardContent className=" p-0 pt-3">
        <ul className="space-y-2">
          {features.map((feature, index) => (
            <li key={index} className="">
              <div className="text-colors-text-core-standard">
                {feature.name}
              </div>
              <span className="text-sm">
                <span className="font-medium">{feature.value}</span>
              </span>
            </li>
          ))}
        </ul>
      </CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/profile-setting/plan/pricing-card.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): PricingCard
**Imports** (5): @/components/ui/badge, @/components/ui/button, @/components/ui/card, @/lib/utils, lucide-react

## Detailed Component Breakdown

### Component/Function: `PricingCard`


## Dependencies & Imports

- `@/components/ui/badge`
- `@/components/ui/button`
- `@/components/ui/card`
- `@/lib/utils`
- `lucide-react`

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

- Potential test files: `web/src/pages/profile-setting/plan/pricing-card.tsx`, `web/src/pages/profile-setting/plan/pricing-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [pricing-card.tsx_kw.md](./pricing-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.011206*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
