# Documentation: bug_report.yml

**Path**: `.github/ISSUE_TEMPLATE/bug_report.yml`  
**Lines**: 73  
**Size**: 2372 bytes  
**Type**: .yml  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:24
- **Permissions**: 644

## Original Source Code

```yml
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

## Overview

YAML configuration file with 73 lines.

**Top-level configuration keys** (5): name, description, title, labels, body

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `.github/ISSUE_TEMPLATE/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_bug_report.yml`, `bug_report_test.yml`