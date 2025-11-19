# File Documentation: agent_scenario_request.yml

## File Metadata
- **Path**: `.github/ISSUE_TEMPLATE/agent_scenario_request.yml`
- **Type**: YAML Configuration
- **Size**: 2,060 bytes (2.01 KB)
- **Lines**: 46
- **Words**: 243
- **Characters**: 1,992
- **Last Modified**: 2025-11-19T02:13:23.652575
- **Extension**: `.yml`

## Original Source

```yaml
name: "❤️‍🔥ᴬᴳᴱᴺᵀ Agent scenario request"
description: Propose a agent scenario request for RAGFlow.
title: "[Agent Scenario Request]: "
labels: ["❤️‍🔥ᴬᴳᴱᴺᵀ agent scenario"]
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
      label: Is your feature request related to a scenario?
      description: |
        A clear and concise description of what the scenario is. Ex. I'm always frustrated when [...]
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

## High-Level Overview

This is a YAML Configuration located at `.github/ISSUE_TEMPLATE/agent_scenario_request.yml`.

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

- Potential test files: `.github/ISSUE_TEMPLATE/agent_scenario_request.yml`, `.github/ISSUE_TEMPLATE/agent_scenario_request.yml`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [agent_scenario_request.yml_kw.md](./agent_scenario_request.yml_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.043324*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
