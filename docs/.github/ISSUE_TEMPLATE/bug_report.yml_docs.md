# File Documentation: bug_report.yml

## File Metadata
- **Path**: `.github/ISSUE_TEMPLATE/bug_report.yml`
- **Type**: YAML Configuration
- **Size**: 2,408 bytes (2.35 KB)
- **Lines**: 73
- **Words**: 282
- **Characters**: 2,372
- **Last Modified**: 2025-11-19T02:13:23.652575
- **Extension**: `.yml`

## Original Source

```yaml
name: "🐞 Bug Report"
description: Create a bug issue for RAGFlow
title: "[Bug]: "
labels: ["🐞 bug"]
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
    value: "Please provide the following information to help us understand the issue."
- type: input
  attributes:
    label: RAGFlow workspace code commit ID
    description: Enter the commit ID associated with the issue.
    placeholder: e.g., 26d3480e
  validations:
    required: true
- type: input
  attributes:
    label: RAGFlow image version
    description: Enter the image version(shown in RAGFlow UI, `System` page) associated with the issue.
    placeholder: e.g., 26d3480e(v0.13.0~174)
  validations:
    required: true
- type: textarea
  attributes:
    label: Other environment information
    description: |
      Enter the environment details:
      value: |
      - Hardware parameters:
      - OS type:
      - Others:
    render: Markdown
  validations:
    required: false
- type: textarea
  attributes:
    label: Actual behavior
    description: Describe what you encountered.
  validations:
    required: true
- type: textarea
  attributes:
    label: Expected behavior
    description: Describe what you expected.
  validations:
    required: false
- type: textarea
  attributes:
    label: Steps to reproduce
    description: Steps to reproduce what you encountered.
    render: Markdown
  validations:
    required: true
- type: textarea
  attributes:
    label: Additional information
    description: |
      Log, error message, or any other information can help find the root cause.
  validations:
    required: false
```

## High-Level Overview

This is a YAML Configuration located at `.github/ISSUE_TEMPLATE/bug_report.yml`.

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

- Potential test files: `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/ISSUE_TEMPLATE/bug_report.yml`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [bug_report.yml_kw.md](./bug_report.yml_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.044989*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
