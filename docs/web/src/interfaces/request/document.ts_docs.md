# Documentation: document.ts

**Path**: `web/src/interfaces/request/document.ts`  
**Lines**: 19  
**Size**: 420 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
export interface IChangeParserConfigRequestBody {
  pages: number[][];
  chunk_token_num: number;
  layout_recognize: boolean;
  task_page_size: number;
}

export interface IChangeParserRequestBody {
  parser_id: string;
  pipeline_id: string;
  doc_id: string;
  parser_config: IChangeParserConfigRequestBody;
}

export interface IDocumentMetaRequestBody {
  documentId: string;
  meta: string; // json format string
}

```

## Overview

**Interfaces** (3): IChangeParserConfigRequestBody, IChangeParserRequestBody, IDocumentMetaRequestBody


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/interfaces/request/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_document.ts`, `document_test.ts`