# File Documentation: interface.ts

## File Metadata
- **Path**: `web/src/pages/dataflow-result/interface.ts`
- **Type**: TypeScript Source Code
- **Size**: 3,348 bytes (3.27 KB)
- **Lines**: 154
- **Words**: 291
- **Characters**: 3,348
- **Last Modified**: 2025-11-19T02:13:24.725587
- **Extension**: `.ts`

## Original Source

```typescript
import { PipelineResultSearchParams } from './constant';

export interface ComponentParams {
  debug_inputs: Record<string, any>;
  delay_after_error: number;
  description: string;
  exception_default_value: any;
  exception_goto: any;
  exception_method: any;
  inputs: Record<string, any>;
  field_name: string;
  max_retries: number;
  message_history_window_size: number;
  outputs: {
    _created_time: Record<string, any>;
    _elapsed_time: Record<string, any>;
    name: Record<string, any>;
    output_format: { type: string; value: string };
    json: { type: string; value: string };
  };
  persist_logs: boolean;
  timeout: number;
}

interface ComponentObject {
  component_name: string;
  params: ComponentParams;
}
export interface IDslComponent {
  downstream: Array<string>;
  obj: ComponentObject;
  upstream: Array<string>;
}

interface NodeData {
  label: string;
  name: string;
  form?: {
    outputs?: Record<
      string,
      {
        type: string;
        value: string | Array<Record<string, any>> | number;
      }
    >;
    setups?: Array<Record<string, any>>;
    chunk_token_size?: number;
    delimiters?: Array<{
      value: string;
    }>;
    overlapped_percent?: number;
  };
}

interface EdgeData {
  isHovered: boolean;
}

interface Position {
  x: number;
  y: number;
}

interface Measured {
  height: number;
  width: number;
}

interface Node {
  data: NodeData;
  dragging: boolean;
  id: string;
  measured: Measured;
  position: Position;
  selected: boolean;
  sourcePosition: string;
  targetPosition: string;
  type: string;
}

interface Edge {
  data: EdgeData;
  id: string;
  source: string;
  sourceHandle: string;
  target: string;
  targetHandle: string;
}
interface GraphData {
  edges: Edge[];
  nodes: Node[];
}

export interface IPipelineFileLogDetail {
  avatar: string;
  create_date: string;
  create_time: number;
  document_id: string;
  document_name: string;
  document_suffix: string;
  document_type: string;
  dsl: {
    components: {
      [key: string]: IDslComponent;
    };
    graph: GraphData;
    task_id: string;
    path: Array<string>;
  };
  id: string;
  kb_id: string;
  operation_status: string;
  parser_id: string;
  pipeline_id: string;
  pipeline_title: string;
  process_begin_at: string;
  process_duration: number;
  progress: number;
  progress_msg: string;
  source_from: string;
  status: string;
  task_type: string;
  tenant_id: string;
  update_date: string;
  update_time: number;
}

export interface IChunk {
  available_int?: number; // Whether to enable, 0: not enabled, 1: enabled
  chunk_id?: string;
  content_with_weight?: string;
  doc_id?: string;
  doc_name?: string;
  image_id?: string;
  important_kwd?: string[];
  question_kwd?: string[]; // keywords
  tag_kwd?: string[];
  positions: number[][];
  tag_feas?: Record<string, number>;
  text: string;
}

export interface NavigateToDataflowResultProps {
  id: string;
  [PipelineResultSearchParams.KnowledgeId]?: string;
  [PipelineResultSearchParams.DocumentId]: string;
  [PipelineResultSearchParams.AgentId]?: string;
  [PipelineResultSearchParams.AgentTitle]?: string;
  [PipelineResultSearchParams.IsReadOnly]?: string;
  [PipelineResultSearchParams.Type]: string;
  [PipelineResultSearchParams.CreatedBy]?: string;
  [PipelineResultSearchParams.DocumentExtension]?: string;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataflow-result/interface.ts`.

## Structure Analysis

**Exports** (5): interface, interface, interface, interface, interface
**Imports** (1): ./constant

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./constant`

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

- Potential test files: `web/src/pages/dataflow-result/interface.ts`, `web/src/pages/dataflow-result/interface.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [interface.ts_kw.md](./interface.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.203456*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
