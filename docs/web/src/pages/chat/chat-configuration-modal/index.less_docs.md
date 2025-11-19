# Documentation: index.less

**Path**: `web/src/pages/chat/chat-configuration-modal/index.less`  
**Lines**: 58  
**Size**: 894 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
.chatConfigurationDescription {
  font-size: 14px;
}

.variableContainer {
  padding-bottom: 20px;
  .variableAlign {
    text-align: end;
  }

  .variableLabel {
    margin-right: 14px;
  }

  .variableIcon {
    margin-inline-start: 4px;
    color: rgba(0, 0, 0, 0.45);
    cursor: help;
    writing-mode: horizontal-tb;
  }

  .variableTable {
    margin-top: 14px;
  }
  .editableRow {
    :global(.editable-cell) {
      position: relative;
    }

    :global(.editable-cell-value-wrap) {
      padding: 5px 12px;
      cursor: pointer;
      height: 22px !important;
    }
    &:hover {
      :global(.editable-cell-value-wrap) {
        padding: 4px 11px;
        border: 1px solid #d9d9d9;
        border-radius: 2px;
      }
    }
  }
}

.segmentedHidden {
  opacity: 0;
  height: 0;
  width: 0;
  margin: 0;
}

.sliderInputNumber {
  width: 80px;
}
.variableSlider {
  width: 100%;
}

```

## Overview

File with 58 lines and 894 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/pages/chat/chat-configuration-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`