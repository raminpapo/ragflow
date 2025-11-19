# File Documentation: constant.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/tool-form/constant.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,498 bytes (1.46 KB)
- **Lines**: 41
- **Words**: 152
- **Characters**: 1,498
- **Last Modified**: 2025-11-19T02:13:24.638587
- **Extension**: `.tsx`

## Original Source

```tsx
import { Operator } from '../../constant';
import AkShareForm from '../akshare-form';
import ArXivForm from './arxiv-form';
import BingForm from './bing-form';
import CrawlerForm from './crawler-form';
import DuckDuckGoForm from './duckduckgo-form';
import EmailForm from './email-form';
import ExeSQLForm from './exesql-form';
import GithubForm from './github-form';
import GoogleForm from './google-form';
import GoogleScholarForm from './google-scholar-form';
import PubMedForm from './pubmed-form';
import RetrievalForm from './retrieval-form';
import SearXNGForm from './searxng-form';
import TavilyForm from './tavily-form';
import WenCaiForm from './wencai-form';
import WikipediaForm from './wikipedia-form';
import YahooFinanceForm from './yahoo-finance-form';

export const ToolFormConfigMap = {
  [Operator.Retrieval]: RetrievalForm,
  [Operator.Code]: () => <div></div>,
  [Operator.DuckDuckGo]: DuckDuckGoForm,
  [Operator.Wikipedia]: WikipediaForm,
  [Operator.PubMed]: PubMedForm,
  [Operator.ArXiv]: ArXivForm,
  [Operator.Google]: GoogleForm,
  [Operator.Bing]: BingForm,
  [Operator.GoogleScholar]: GoogleScholarForm,
  [Operator.GitHub]: GithubForm,
  [Operator.ExeSQL]: ExeSQLForm,
  [Operator.AkShare]: AkShareForm,
  [Operator.YahooFinance]: YahooFinanceForm,
  [Operator.Crawler]: CrawlerForm,
  [Operator.Email]: EmailForm,
  [Operator.TavilySearch]: TavilyForm,
  [Operator.TavilyExtract]: TavilyForm,
  [Operator.WenCai]: WenCaiForm,
  [Operator.SearXNG]: SearXNGForm,
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/tool-form/constant.tsx`.

## Structure Analysis

**Exports** (1): ToolFormConfigMap
**Imports** (18): ../../constant, ../akshare-form, ./arxiv-form, ./bing-form, ./crawler-form, ./duckduckgo-form, ./email-form, ./exesql-form, ./github-form, ./google-form, ./google-scholar-form, ./pubmed-form, ./retrieval-form, ./searxng-form, ./tavily-form, ./wencai-form, ./wikipedia-form, ./yahoo-finance-form

## Detailed Component Breakdown

### Component/Function: `ToolFormConfigMap`


## Dependencies & Imports

- `../../constant`
- `../akshare-form`
- `./arxiv-form`
- `./bing-form`
- `./crawler-form`
- `./duckduckgo-form`
- `./email-form`
- `./exesql-form`
- `./github-form`
- `./google-form`
- `./google-scholar-form`
- `./pubmed-form`
- `./retrieval-form`
- `./searxng-form`
- `./tavily-form`
- `./wencai-form`
- `./wikipedia-form`
- `./yahoo-finance-form`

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

- Potential test files: `web/src/pages/agent/form/tool-form/constant.tsx`, `web/src/pages/agent/form/tool-form/constant.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

26 keywords identified. See [constant.tsx_kw.md](./constant.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.329634*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
