# Documentation: tool_call_summary.md

**Path**: `rag/prompts/tool_call_summary.md`  
**Lines**: 20  
**Size**: 964 bytes  
**Type**: .md  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```md
**Task Instruction:**

You are tasked with reading and analyzing tool call result based on the following inputs: **Inputs for current call**, and **Results**. Your objective is to extract relevant and helpful information for **Inputs for current call** from the **Results** and seamlessly integrate this information into the previous steps to continue reasoning for the original question.

**Guidelines:**

1. **Analyze the Results:**
  - Carefully review the content of each results of tool call.
  - Identify factual information that is relevant to the **Inputs for current call** and can aid in the reasoning process for the original question.

2. **Extract Relevant Information:**
  - Select the information from the Searched Web Pages that directly contributes to advancing the previous reasoning steps.
  - Ensure that the extracted information is accurate and relevant.

  - **Inputs for current call:**  
  {{ inputs }}

  - **Results:**  
  {{ results }}

```

## Overview

Markdown documentation file.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `rag/prompts/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_tool_call_summary.md`, `tool_call_summary_test.md`