# Documentation: question.yml

**Path**: `.github/ISSUE_TEMPLATE/question.yml`  
**Lines**: 28  
**Size**: 1247 bytes  
**Type**: .yml  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:24
- **Permissions**: 644

## Original Source Code

```yml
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

## Overview

YAML configuration file with 28 lines.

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

**Test files**: Look for `test_question.yml`, `question_test.yml`