# File Documentation: form-config-map.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form-sheet/form-config-map.tsx`
- **Type**: TypeScript React Component
- **Size**: 5,415 bytes (5.29 KB)
- **Lines**: 199
- **Words**: 486
- **Characters**: 5,415
- **Last Modified**: 2025-11-19T02:13:24.583586
- **Extension**: `.tsx`

## Original Source

```tsx
import { Operator } from '../constant';
import AgentForm from '../form/agent-form';
import AkShareForm from '../form/akshare-form';
import ArXivForm from '../form/arxiv-form';
import BeginForm from '../form/begin-form';
import BingForm from '../form/bing-form';
import CategorizeForm from '../form/categorize-form';
import CodeForm from '../form/code-form';
import CrawlerForm from '../form/crawler-form';
import DataOperationsForm from '../form/data-operations-form';
import DuckDuckGoForm from '../form/duckduckgo-form';
import EmailForm from '../form/email-form';
import ExeSQLForm from '../form/exesql-form';
import ExtractorForm from '../form/extractor-form';
import GithubForm from '../form/github-form';
import GoogleForm from '../form/google-form';
import GoogleScholarForm from '../form/google-scholar-form';
import HierarchicalMergerForm from '../form/hierarchical-merger-form';
import InvokeForm from '../form/invoke-form';
import IterationForm from '../form/iteration-form';
import IterationStartForm from '../form/iteration-start-from';
import Jin10Form from '../form/jin10-form';
import KeywordExtractForm from '../form/keyword-extract-form';
import ListOperationsForm from '../form/list-operations-form';
import MessageForm from '../form/message-form';
import ParserForm from '../form/parser-form';
import PubMedForm from '../form/pubmed-form';
import QWeatherForm from '../form/qweather-form';
import RelevantForm from '../form/relevant-form';
import RetrievalForm from '../form/retrieval-form/next';
import RewriteQuestionForm from '../form/rewrite-question-form';
import SearXNGForm from '../form/searxng-form';
import SplitterForm from '../form/splitter-form';
import StringTransformForm from '../form/string-transform-form';
import SwitchForm from '../form/switch-form';
import TavilyExtractForm from '../form/tavily-extract-form';
import TavilyForm from '../form/tavily-form';
import TokenizerForm from '../form/tokenizer-form';
import ToolForm from '../form/tool-form';
import TuShareForm from '../form/tushare-form';
import UserFillUpForm from '../form/user-fill-up-form';
import VariableAggregatorForm from '../form/variable-aggregator-form';
import VariableAssignerForm from '../form/variable-assigner-form';
import WenCaiForm from '../form/wencai-form';
import WikipediaForm from '../form/wikipedia-form';
import YahooFinanceForm from '../form/yahoo-finance-form';

export const FormConfigMap = {
  [Operator.Begin]: {
    component: BeginForm,
  },
  [Operator.Retrieval]: {
    component: RetrievalForm,
  },
  [Operator.Categorize]: {
    component: CategorizeForm,
  },
  [Operator.Message]: {
    component: MessageForm,
  },
  [Operator.Relevant]: {
    component: RelevantForm,
  },
  [Operator.RewriteQuestion]: {
    component: RewriteQuestionForm,
  },
  [Operator.Code]: {
    component: CodeForm,
  },
  [Operator.WaitingDialogue]: {
    component: CodeForm,
  },
  [Operator.Agent]: {
    component: AgentForm,
  },
  [Operator.DuckDuckGo]: {
    component: DuckDuckGoForm,
  },
  [Operator.KeywordExtract]: {
    component: KeywordExtractForm,
  },
  [Operator.Wikipedia]: {
    component: WikipediaForm,
  },
  [Operator.PubMed]: {
    component: PubMedForm,
  },
  [Operator.ArXiv]: {
    component: ArXivForm,
  },
  [Operator.Google]: {
    component: GoogleForm,
  },
  [Operator.Bing]: {
    component: BingForm,
  },
  [Operator.GoogleScholar]: {
    component: GoogleScholarForm,
  },
  [Operator.GitHub]: {
    component: GithubForm,
  },
  [Operator.QWeather]: {
    component: QWeatherForm,
  },
  [Operator.ExeSQL]: {
    component: ExeSQLForm,
  },
  [Operator.Switch]: {
    component: SwitchForm,
  },
  [Operator.WenCai]: {
    component: WenCaiForm,
  },
  [Operator.AkShare]: {
    component: AkShareForm,
  },
  [Operator.YahooFinance]: {
    component: YahooFinanceForm,
  },
  [Operator.Jin10]: {
    component: Jin10Form,
  },
  [Operator.TuShare]: {
    component: TuShareForm,
  },
  [Operator.Crawler]: {
    component: CrawlerForm,
  },
  [Operator.Invoke]: {
    component: InvokeForm,
  },
  [Operator.SearXNG]: {
    component: SearXNGForm,
  },
  [Operator.Note]: {
    component: () => <></>,
  },
  [Operator.Email]: {
    component: EmailForm,
  },
  [Operator.Iteration]: {
    component: IterationForm,
  },
  [Operator.IterationStart]: {
    component: IterationStartForm,
  },
  [Operator.Tool]: {
    component: ToolForm,
  },
  [Operator.TavilySearch]: {
    component: TavilyForm,
  },
  [Operator.UserFillUp]: {
    component: UserFillUpForm,
  },
  [Operator.StringTransform]: {
    component: StringTransformForm,
  },
  [Operator.TavilyExtract]: {
    component: TavilyExtractForm,
  },
  [Operator.Placeholder]: {
    component: () => <></>,
  },
  // pipeline
  [Operator.File]: {
    component: () => <></>,
  },
  [Operator.Parser]: {
    component: ParserForm,
  },
  [Operator.Tokenizer]: {
    component: TokenizerForm,
  },
  [Operator.Splitter]: {
    component: SplitterForm,
  },
  [Operator.HierarchicalMerger]: {
    component: HierarchicalMergerForm,
  },
  [Operator.Extractor]: {
    component: ExtractorForm,
  },
  [Operator.DataOperations]: {
    component: DataOperationsForm,
  },
  [Operator.ListOperations]: {
    component: ListOperationsForm,
  },
  [Operator.VariableAssigner]: {
    component: VariableAssignerForm,
  },

  [Operator.VariableAggregator]: {
    component: VariableAggregatorForm,
  },
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form-sheet/form-config-map.tsx`.

## Structure Analysis

**Exports** (1): FormConfigMap
**Imports** (46): ../constant, ../form/agent-form, ../form/akshare-form, ../form/arxiv-form, ../form/begin-form, ../form/bing-form, ../form/categorize-form, ../form/code-form, ../form/crawler-form, ../form/data-operations-form, ../form/duckduckgo-form, ../form/email-form, ../form/exesql-form, ../form/extractor-form, ../form/github-form, ../form/google-form, ../form/google-scholar-form, ../form/hierarchical-merger-form, ../form/invoke-form, ../form/iteration-form

## Detailed Component Breakdown

### Component/Function: `FormConfigMap`


## Dependencies & Imports

- `../constant`
- `../form/agent-form`
- `../form/akshare-form`
- `../form/arxiv-form`
- `../form/begin-form`
- `../form/bing-form`
- `../form/categorize-form`
- `../form/code-form`
- `../form/crawler-form`
- `../form/data-operations-form`
- `../form/duckduckgo-form`
- `../form/email-form`
- `../form/exesql-form`
- `../form/extractor-form`
- `../form/github-form`
- `../form/google-form`
- `../form/google-scholar-form`
- `../form/hierarchical-merger-form`
- `../form/invoke-form`
- `../form/iteration-form`
- `../form/iteration-start-from`
- `../form/jin10-form`
- `../form/keyword-extract-form`
- `../form/list-operations-form`
- `../form/message-form`
- `../form/parser-form`
- `../form/pubmed-form`
- `../form/qweather-form`
- `../form/relevant-form`
- `../form/retrieval-form/next`
- `../form/rewrite-question-form`
- `../form/searxng-form`
- `../form/splitter-form`
- `../form/string-transform-form`
- `../form/switch-form`
- `../form/tavily-extract-form`
- `../form/tavily-form`
- `../form/tokenizer-form`
- `../form/tool-form`
- `../form/tushare-form`
- `../form/user-fill-up-form`
- `../form/variable-aggregator-form`
- `../form/variable-assigner-form`
- `../form/wencai-form`
- `../form/wikipedia-form`
- `../form/yahoo-finance-form`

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

- Potential test files: `web/src/pages/agent/form-sheet/form-config-map.tsx`, `web/src/pages/agent/form-sheet/form-config-map.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

64 keywords identified. See [form-config-map.tsx_kw.md](./form-config-map.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.848696*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
