# File Documentation: applications.tsx

## File Metadata
- **Path**: `web/src/pages/home/applications.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,423 bytes (2.37 KB)
- **Lines**: 75
- **Words**: 238
- **Characters**: 2,423
- **Last Modified**: 2025-11-19T02:13:24.772588
- **Extension**: `.tsx`

## Original Source

```tsx
import { CardSineLineContainer } from '@/components/card-singleline-container';
import { HomeIcon } from '@/components/svg-icon';
import { Segmented, SegmentedValue } from '@/components/ui/segmented';
import { Routes } from '@/routes';
import { useCallback, useMemo, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { useNavigate } from 'umi';
import { Agents } from './agent-list';
import { SeeAllAppCard } from './application-card';
import { ChatList } from './chat-list';
import { SearchList } from './search-list';

const IconMap = {
  [Routes.Chats]: 'chats',
  [Routes.Searches]: 'searches',
  [Routes.Agents]: 'agents',
};

export function Applications() {
  const [val, setVal] = useState(Routes.Chats);
  const { t } = useTranslation();
  const navigate = useNavigate();

  const handleNavigate = useCallback(() => {
    navigate(val);
  }, [navigate, val]);

  const options = useMemo(
    () => [
      { value: Routes.Chats, label: t('chat.chatApps') },
      { value: Routes.Searches, label: t('search.searchApps') },
      { value: Routes.Agents, label: t('header.flow') },
    ],
    [t],
  );

  const handleChange = (path: SegmentedValue) => {
    setVal(path as Routes);
  };

  return (
    <section className="mt-12">
      <div className="flex justify-between items-center mb-5">
        <h2 className="text-2xl font-semibold flex gap-2.5">
          {/* <IconFont
            name={IconMap[val as keyof typeof IconMap]}
            className="size-8"
          ></IconFont> */}
          <HomeIcon
            name={`${IconMap[val as keyof typeof IconMap]}`}
            width={'32'}
          />
          {options.find((x) => x.value === val)?.label}
        </h2>
        <Segmented
          options={options}
          value={val}
          onChange={handleChange}
          buttonSize="xl"
          // className="bg-bg-card border border-border-button rounded-lg"
          // activeClassName="bg-text-primary border-none rounded-lg"
        ></Segmented>
      </div>
      {/* <div className="flex flex-wrap gap-4"> */}
      <CardSineLineContainer>
        {val === Routes.Agents && <Agents></Agents>}
        {val === Routes.Chats && <ChatList></ChatList>}
        {val === Routes.Searches && <SearchList></SearchList>}
        {<SeeAllAppCard click={handleNavigate}></SeeAllAppCard>}
      </CardSineLineContainer>
      {/* </div> */}
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/home/applications.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): Applications
**Imports** (11): @/components/card-singleline-container, @/components/svg-icon, @/components/ui/segmented, @/routes, react, react-i18next, umi, ./agent-list, ./application-card, ./chat-list, ./search-list

## Detailed Component Breakdown

### Component/Function: `IconMap`

### Component/Function: `Applications`


## Dependencies & Imports

- `./agent-list`
- `./application-card`
- `./chat-list`
- `./search-list`
- `@/components/card-singleline-container`
- `@/components/svg-icon`
- `@/components/ui/segmented`
- `@/routes`
- `react-i18next`
- `react`
- `umi`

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

- Potential test files: `web/src/pages/home/applications.tsx`, `web/src/pages/home/applications.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [applications.tsx_kw.md](./applications.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.699539*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
