# Documentation: feature_request.yml

**Path**: `.github/ISSUE_TEMPLATE/feature_request.yml`  
**Lines**: 52  
**Size**: 2179 bytes  
**Type**: .yml  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:24
- **Permissions**: 644

## Original Source Code

```yml
name: "💞 Feature request"
description: Propose a feature request for RAGFlow.
title: "[Feature Request]: "
labels: ["💞 feature"]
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
  - type: textarea
    attributes:
      label: Is your feature request related to a problem?
      description: |
        A clear and concise description of what the problem is. Ex. I'm always frustrated when [...]
      render: Markdown
    validations:
      required: false
  - type: textarea
    attributes:
      label: Describe the feature you'd like
      description: A clear and concise description of what you want to happen.
    validations:
      required: true
  - type: textarea
    attributes:
      label: Describe implementation you've considered
      description: A clear and concise description of implementation you've considered or investigated.
    validations:
      required: false
  - type: textarea
    attributes:
      label: Documentation, adoption, use case
      description: If you can, explain some scenarios how users might use this, situations it would be helpful in. Any API designs, mockups, or diagrams are also helpful.
      render: Markdown
    validations:
      required: false
  - type: textarea
    attributes:
      label: Additional information
      description: |
        Add any other context or screenshots about the feature request here.
    validations:
      required: false
```

## Overview

YAML configuration file with 52 lines.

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

**Test files**: Look for `test_feature_request.yml`, `feature_request_test.yml`