# Documentation: base.ts

**Path**: `web/src/interfaces/request/base.ts`  
**Lines**: 8  
**Size**: 209 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
export interface IPaginationRequestBody {
  keywords?: string;
  page?: number;
  page_size?: number; // name|create|doc_num|create_time|update_time, default：create_time
  orderby?: string;
  desc?: string;
}

```

## Overview

**Interfaces** (1): IPaginationRequestBody


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/interfaces/request/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_base.ts`, `base_test.ts`