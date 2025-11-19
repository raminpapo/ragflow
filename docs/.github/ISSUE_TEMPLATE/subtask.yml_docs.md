# Documentation: subtask.yml

**Path**: `.github/ISSUE_TEMPLATE/subtask.yml`  
**Lines**: 30  
**Size**: 720 bytes  
**Type**: .yml  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:24
- **Permissions**: 644

## Original Source Code

```yml
name: Subtask
description: "Propose a subtask for RAGFlow"
title: "[Subtask]: "
labels: [subtask]

body:
  - type: textarea
    attributes:
      label: Parent Issue
      description: Write the ID of the parent issue
      placeholder: "Parent issue: #"
    validations:
      required: true

  - type: textarea
    attributes:
      label: Detail of Subtask
      description: |
        Describe the functions that this subtask should implement
    validations:
      required: true

  - type: textarea
    attributes:
      label: Describe implementation you've considered
      description: A clear and concise description of implementation you've considered or investigated.
    validations:
      required: false


```

## Overview

YAML configuration file with 30 lines.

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

**Test files**: Look for `test_subtask.yml`, `subtask_test.yml`