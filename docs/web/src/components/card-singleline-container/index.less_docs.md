# Documentation: index.less

**Path**: `web/src/components/card-singleline-container/index.less`  
**Lines**: 47  
**Size**: 987 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
.single :nth-child(n + 2):not(:last-child) {
  display: none;
}
.single :nth-child(-n + 1):not(:last-child) {
  display: flex;
}
@media (min-width: 640px) {
  .single :nth-child(n + 2):not(:last-child) {
    display: none;
  }
  .single :nth-child(-n + 1):not(:last-child) {
    display: flex;
  }
}
@media (min-width: 768px) {
  .single :nth-child(n + 3):not(:last-child) {
    display: none;
  }
  .single :nth-child(-n + 2):not(:last-child) {
    display: flex;
  }
}
@media (min-width: 1024px) {
  .single :nth-child(n + 4):not(:last-child) {
    display: none;
  }
  .single :nth-child(-n + 3):not(:last-child) {
    display: flex;
  }
}
@media (min-width: 1280px) {
  .single :nth-child(n + 5):not(:last-child) {
    display: none;
  }
  .single :nth-child(-n + 4):not(:last-child) {
    display: flex;
  }
}
@media (min-width: 1536px) {
  .single :nth-child(n + 6):not(:last-child) {
    display: none;
  }
  .single :nth-child(-n + 5):not(:last-child) {
    display: flex;
  }
}

```

## Overview

File with 47 lines and 987 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/components/card-singleline-container/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`