# Documentation: applications.tsx

**Path**: `web/src/pages/home/applications.tsx`  
**Lines**: 75  
**Size**: 2423 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (11 total):
```typescript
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
```

**Functions/Constants** (6): IconMap, Applications, navigate, handleNavigate, options, handleChange


## Detailed Component Walkthrough

### `Applications`
**Type**: Function/Component

### `handleChange`
**Type**: Function/Component
**Parameters**: `path: SegmentedValue`


## Dependencies and Relationships

**External Dependencies** (7): @/components/card-singleline-container, @/components/svg-icon, @/components/ui/segmented, @/routes, react, react-i18next, umi
**Relative Imports** (4): ./agent-list, ./application-card, ./chat-list, ./search-list

**Related Files in `web/src/pages/home/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_applications.tsx`, `applications_test.tsx`