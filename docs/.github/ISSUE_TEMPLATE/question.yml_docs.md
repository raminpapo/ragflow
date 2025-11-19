# File Documentation: question.yml

## File Metadata
- **Path**: `.github/ISSUE_TEMPLATE/question.yml`
- **Type**: YAML Configuration
- **Size**: 1,295 bytes (1.26 KB)
- **Lines**: 28
- **Words**: 161
- **Characters**: 1,247
- **Last Modified**: 2025-11-19T02:13:23.653575
- **Extension**: `.yml`

## Original Source

```yaml
name: "🙋‍♀️ Question"
description: Ask questions on RAGFlow
title: "[Question]: "
labels: ["🙋‍♀️ question"]
body:
- type: checkboxes
  attributes:
    label: Self Checks
    description: "Please check the following in order to be responded in time :)"
    options:
      - label: I have searched for existing issues [search for existing issues](https://github.com/infiniflow/ragflow/issues), including closed ones.
        required: true
      - label: I confirm that I am using English to submit this report ([Language Policy](https://github.com/infiniflow/ragflow/issues/5910)).
        required: true
      - label: Non-english title submitions will be closed directly ( 非英文标题的提交将会被直接关闭 ) ([Language Policy](https://github.com/infiniflow/ragflow/issues/5910)).
        required: true
      - label: "Please do not modify this template :) and fill in all the required fields."
        required: true
- type: markdown
  attributes:
    value: |
      If the previous templates don't fit with what you'd like to report or ask, please use this general question template to file issue.
- type: textarea
  attributes:
    label: Describe your problem
    description: A clear and concise description of your problem.
  validations:
    required: true
```

## High-Level Overview

This is a YAML Configuration located at `.github/ISSUE_TEMPLATE/question.yml`.

## Structure Analysis

**Configuration File**: Contains structured data/configuration.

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

- Potential test files: `.github/ISSUE_TEMPLATE/question.yml`, `.github/ISSUE_TEMPLATE/question.yml`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [question.yml_kw.md](./question.yml_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.047787*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
