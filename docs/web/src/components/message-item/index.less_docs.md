# File Documentation: index.less

## File Metadata
- **Path**: `web/src/components/message-item/index.less`
- **Type**: Text File (.less)
- **Size**: 1,055 bytes (1.03 KB)
- **Lines**: 63
- **Words**: 97
- **Characters**: 1,055
- **Last Modified**: 2025-11-19T02:13:24.442584
- **Extension**: `.less`

## Original Source

```
.messageItem {
  padding: 24px 0;
  .messageItemSection {
    display: inline-block;
  }
  .messageItemSectionLeft {
    width: 80%;
  }
  .messageItemContent {
    display: inline-flex;
    gap: 20px;
  }
  .messageItemContentReverse {
    flex-direction: row-reverse;
  }

  .messageTextBase() {
    padding: 6px 10px;
    border-radius: 8px;
    & > p {
      margin: 0;
    }
  }
  .messageText {
    .chunkText();
    .messageTextBase();
    // background-color: #e6f4ff;
    word-break: break-word;
  }
  .messageTextDark {
    .chunkText();
    .messageTextBase();
    word-break: break-word;
    :global(section.think) {
      color: rgb(166, 166, 166);
      border-left-color: rgb(78, 78, 86);
    }
  }

  .messageUserText {
    .chunkText();
    .messageTextBase();
    background-color: rgba(255, 255, 255, 0.3);
    word-break: break-word;
    text-align: justify;
  }
  .messageEmpty {
    width: 300px;
  }

  .thumbnailImg {
    max-width: 20px;
  }
}

.messageItemLeft {
  text-align: left;
}

.messageItemRight {
  text-align: right;
}

```

## High-Level Overview

This is a Text File (.less) located at `web/src/components/message-item/index.less`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `web/src/components/message-item/index.less`, `web/src/components/message-item/index.less`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [index.less_kw.md](./index.less_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.304749*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
