# Documentation: index.tsx

**Path**: `web/src/pages/dataflow-result/components/time-line/index.tsx`  
**Lines**: 96  
**Size**: 2441 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { CustomTimeline, TimelineNode } from '@/components/originui/timeline';
import {
  Blocks,
  File,
  FilePlay,
  FileStack,
  Heading,
  ListPlus,
} from 'lucide-react';
import { useMemo } from 'react';
import { TimelineNodeType } from '../../constant';
import { IPipelineFileLogDetail } from '../../interface';

export type ITimelineNodeObj = {
  title: string;
  icon: JSX.Element;
  clickable?: boolean;
  type: TimelineNodeType;
};

export const TimelineNodeObj = {
  [TimelineNodeType.begin]: {
    title: 'File',
    icon: <File size={13} />,
    clickable: false,
  },
  [TimelineNodeType.parser]: {
    title: 'Parser',
    icon: <FilePlay size={13} />,
  },
  [TimelineNodeType.contextGenerator]: {
    title: 'Context Generator',
    icon: <FileStack size={13} />,
  },
  [TimelineNodeType.titleSplitter]: {
    title: 'Title Splitter',
    icon: <Heading size={13} />,
  },
  [TimelineNodeType.characterSplitter]: {
    title: 'Character Splitter',
    icon: <Blocks size={13} />,
  },
  [TimelineNodeType.tokenizer]: {
    title: 'Tokenizer',
    icon: <ListPlus size={13} />,
    clickable: false,
  },
};
export interface TimelineDataFlowProps {
  activeId: number | string;
  activeFunc: (id: number | string, step: TimelineNode) => void;
  data: IPipelineFileLogDetail;
  timelineNodes: TimelineNode[];
}
const TimelineDataFlow = ({
  activeFunc,
  activeId,
  data,
  timelineNodes,
}: TimelineDataFlowProps) => {
  // const [timelineNodeArr,setTimelineNodeArr] = useState<ITimelineNodeObj & {id: number | string}>()

  const activeStep = useMemo(() => {
    const index = timelineNodes.findIndex((node) => node.id === activeId);
    return index > -1 ? index + 1 : 0;
  }, [activeId, timelineNodes]);
  const handleStepChange = (step: number, id: string | number) => {
    activeFunc?.(
      id,
      timelineNodes.find((node) => node.id === activeStep) as TimelineNode,
    );
  };

  return (
    <div className="">
      <div>
        <CustomTimeline
          nodes={timelineNodes as TimelineNode[]}
          activeStep={activeStep}
          onStepChange={handleStepChange}
          orientation="horizontal"
          lineStyle="solid"
          nodeSize={24}
          activeStyle={{
            nodeSize: 30,
            iconColor: 'rgb(var(--accent-primary))',
            textColor: 'rgb(var(--accent-primary))',
          }}
        />
      </div>
    </div>
  );
};

export default TimelineDataFlow;

```

## Overview

**Imports** (5 total):
```typescript
import { CustomTimeline, TimelineNode } from '@/components/originui/timeline';
import {
import { useMemo } from 'react';
import { TimelineNodeType } from '../../constant';
import { IPipelineFileLogDetail } from '../../interface';
```

**Interfaces** (1): TimelineDataFlowProps

**Type Definitions** (1): ITimelineNodeObj

**Functions/Constants** (5): TimelineNodeObj, TimelineDataFlow, activeStep, index, handleStepChange


## Detailed Component Walkthrough

### `TimelineDataFlow`
**Type**: Function/Component
**Parameters**: `{
  activeFunc,
  activeId,
  data,
  timelineNodes,
}: TimelineDataFlowProps`

### `handleStepChange`
**Type**: Function/Component
**Parameters**: `step: number, id: string | number`


## Dependencies and Relationships

**External Dependencies** (2): @/components/originui/timeline, react
**Relative Imports** (2): ../../constant, ../../interface

**Related Files in `web/src/pages/dataflow-result/components/time-line/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`