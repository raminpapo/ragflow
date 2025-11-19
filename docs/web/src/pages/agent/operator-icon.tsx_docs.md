# File Documentation: operator-icon.tsx

## File Metadata
- **Path**: `web/src/pages/agent/operator-icon.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,454 bytes (3.37 KB)
- **Lines**: 105
- **Words**: 362
- **Characters**: 3,454
- **Last Modified**: 2025-11-19T02:13:24.671587
- **Extension**: `.tsx`

## Original Source

```tsx
import { ReactComponent as ArxivIcon } from '@/assets/svg/arxiv.svg';
import { ReactComponent as BingIcon } from '@/assets/svg/bing.svg';
import { ReactComponent as CrawlerIcon } from '@/assets/svg/crawler.svg';
import { ReactComponent as DuckIcon } from '@/assets/svg/duck.svg';
import { ReactComponent as GithubIcon } from '@/assets/svg/github.svg';
import { ReactComponent as GoogleScholarIcon } from '@/assets/svg/google-scholar.svg';
import { ReactComponent as GoogleIcon } from '@/assets/svg/google.svg';
import { ReactComponent as PubMedIcon } from '@/assets/svg/pubmed.svg';
import { ReactComponent as SearXNGIcon } from '@/assets/svg/searxng.svg';
import { ReactComponent as TavilyIcon } from '@/assets/svg/tavily.svg';
import { ReactComponent as WenCaiIcon } from '@/assets/svg/wencai.svg';
import { ReactComponent as WikipediaIcon } from '@/assets/svg/wikipedia.svg';
import { ReactComponent as YahooFinanceIcon } from '@/assets/svg/yahoo-finance.svg';

import { IconFont } from '@/components/icon-font';
import { cn } from '@/lib/utils';
import { Columns3, Equal, FileCode, HousePlus, Variable } from 'lucide-react';
import { Operator } from './constant';

interface IProps {
  name: Operator;
  className?: string;
}

export const OperatorIconMap = {
  [Operator.Retrieval]: 'KR',
  [Operator.Begin]: 'house-plus',
  [Operator.Categorize]: 'a-QuestionClassification',
  [Operator.Message]: 'reply',
  [Operator.Iteration]: 'loop',
  [Operator.Switch]: 'condition',
  [Operator.Code]: 'code-set',
  [Operator.Agent]: 'agent-ai',
  [Operator.UserFillUp]: 'await',
  [Operator.StringTransform]: 'a-textprocessing',
  [Operator.Note]: 'notebook-pen',
  [Operator.ExeSQL]: 'executesql-0',
  [Operator.Invoke]: 'httprequest-0',
  [Operator.Email]: 'sendemail-0',
};

export const SVGIconMap = {
  [Operator.ArXiv]: ArxivIcon,
  [Operator.GitHub]: GithubIcon,
  [Operator.Bing]: BingIcon,
  [Operator.DuckDuckGo]: DuckIcon,
  [Operator.Google]: GoogleIcon,
  [Operator.GoogleScholar]: GoogleScholarIcon,
  [Operator.PubMed]: PubMedIcon,
  [Operator.SearXNG]: SearXNGIcon,
  [Operator.TavilyExtract]: TavilyIcon,
  [Operator.TavilySearch]: TavilyIcon,
  [Operator.Wikipedia]: WikipediaIcon,
  [Operator.YahooFinance]: YahooFinanceIcon,
  [Operator.WenCai]: WenCaiIcon,
  [Operator.Crawler]: CrawlerIcon,
};
export const LucideIconMap = {
  [Operator.DataOperations]: FileCode,
  [Operator.ListOperations]: Columns3,
  [Operator.VariableAssigner]: Equal,
  [Operator.VariableAggregator]: Variable,
};

const Empty = () => {
  return <div className="hidden"></div>;
};

const OperatorIcon = ({ name, className }: IProps) => {
  const Icon = OperatorIconMap[name as keyof typeof OperatorIconMap];
  const SvgIcon = SVGIconMap[name as keyof typeof SVGIconMap];
  const LucideIcon = LucideIconMap[name as keyof typeof LucideIconMap];

  if (name === Operator.Begin) {
    return (
      <div
        className={cn(
          'inline-block p-1 bg-accent-primary rounded-sm',
          className,
        )}
      >
        <HousePlus className="rounded size-3" />
      </div>
    );
  }

  if (Icon) {
    return (
      <IconFont name={Icon} className={cn('size-5 ', className)}></IconFont>
    );
  }

  if (LucideIcon) {
    return <LucideIcon className={cn('size-5', className)} />;
  }

  if (SvgIcon) {
    return <SvgIcon className={cn('size-5 fill-current', className)}></SvgIcon>;
  }

  return <Empty></Empty>;
};

export default OperatorIcon;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/operator-icon.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (4): OperatorIconMap, SVGIconMap, LucideIconMap, OperatorIcon
**Imports** (17): @/assets/svg/arxiv.svg, @/assets/svg/bing.svg, @/assets/svg/crawler.svg, @/assets/svg/duck.svg, @/assets/svg/github.svg, @/assets/svg/google-scholar.svg, @/assets/svg/google.svg, @/assets/svg/pubmed.svg, @/assets/svg/searxng.svg, @/assets/svg/tavily.svg, @/assets/svg/wencai.svg, @/assets/svg/wikipedia.svg, @/assets/svg/yahoo-finance.svg, @/components/icon-font, @/lib/utils, lucide-react, ./constant

## Detailed Component Breakdown

### Component/Function: `OperatorIconMap`

### Component/Function: `SVGIconMap`

### Component/Function: `LucideIconMap`

### Component/Function: `Empty`

### Component/Function: `OperatorIcon`

### Component/Function: `Icon`

### Component/Function: `SvgIcon`

### Component/Function: `LucideIcon`


## Dependencies & Imports

- `./constant`
- `@/assets/svg/arxiv.svg`
- `@/assets/svg/bing.svg`
- `@/assets/svg/crawler.svg`
- `@/assets/svg/duck.svg`
- `@/assets/svg/github.svg`
- `@/assets/svg/google-scholar.svg`
- `@/assets/svg/google.svg`
- `@/assets/svg/pubmed.svg`
- `@/assets/svg/searxng.svg`
- `@/assets/svg/tavily.svg`
- `@/assets/svg/wencai.svg`
- `@/assets/svg/wikipedia.svg`
- `@/assets/svg/yahoo-finance.svg`
- `@/components/icon-font`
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

- Potential test files: `web/src/pages/agent/operator-icon.tsx`, `web/src/pages/agent/operator-icon.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

40 keywords identified. See [operator-icon.tsx_kw.md](./operator-icon.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.665488*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
