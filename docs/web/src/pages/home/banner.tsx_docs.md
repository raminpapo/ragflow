# File Documentation: banner.tsx

## File Metadata
- **Path**: `web/src/pages/home/banner.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,635 bytes (1.60 KB)
- **Lines**: 53
- **Words**: 202
- **Characters**: 1,635
- **Last Modified**: 2025-11-19T02:13:24.772588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Card, CardContent } from '@/components/ui/card';
import { ArrowRight, X } from 'lucide-react';
import { useTranslation } from 'react-i18next';

function BannerCard() {
  return (
    <Card className="w-auto border-none h-3/4">
      <CardContent className="p-4">
        <span className="inline-block bg-backgroundCoreWeak rounded-sm px-1 text-xs">
          System
        </span>
        <div className="flex mt-1 gap-4">
          <span className="text-lg truncate">Setting up your LLM</span>
          <ArrowRight />
        </div>
      </CardContent>
    </Card>
  );
}

export function Banner() {
  return (
    <section className="bg-[url('@/assets/banner.png')] bg-cover h-28 rounded-2xl  my-8 flex gap-8 justify-between">
      <div className="h-full text-3xl font-bold items-center inline-flex ml-6">
        Welcome to RAGFlow
      </div>
      <div className="flex justify-between items-center gap-4 mr-5">
        <BannerCard></BannerCard>
        <BannerCard></BannerCard>
        <BannerCard></BannerCard>
        <button
          type="button"
          className="relative p-1 hover:bg-white/10 rounded-full transition-colors"
        >
          <X className="w-6 h-6 text-white" />
        </button>
      </div>
    </section>
  );
}

export function NextBanner() {
  const { t } = useTranslation();
  return (
    <section className="text-5xl pt-10 pb-14 font-bold px-10">
      <span className="text-text-primary">{t('header.welcome')}</span>
      <span className="pl-3 text-transparent bg-clip-text  bg-gradient-to-l from-[#40EBE3] to-[#4A51FF]">
        RAGFlow
      </span>
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/home/banner.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (2): Banner, NextBanner
**Imports** (3): @/components/ui/card, lucide-react, react-i18next

## Detailed Component Breakdown

### Component/Function: `BannerCard`

### Component/Function: `Banner`

### Component/Function: `NextBanner`


## Dependencies & Imports

- `@/components/ui/card`
- `lucide-react`
- `react-i18next`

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

- Potential test files: `web/src/pages/home/banner.tsx`, `web/src/pages/home/banner.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [banner.tsx_kw.md](./banner.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.702506*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
