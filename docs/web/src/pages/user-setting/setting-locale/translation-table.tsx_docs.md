# File Documentation: translation-table.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/setting-locale/translation-table.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,639 bytes (1.60 KB)
- **Lines**: 69
- **Words**: 156
- **Characters**: 1,639
- **Last Modified**: 2025-11-19T02:13:24.821589
- **Extension**: `.tsx`

## Original Source

```tsx
import { Table } from 'antd';
import type { ColumnsType } from 'antd/es/table';
import React from 'react';

type TranslationTableRow = {
  key: string;
  [language: string]: string;
};

interface TranslationTableProps {
  data: TranslationTableRow[];
  languages: string[];
}

const TranslationTable: React.FC<TranslationTableProps> = ({
  data,
  languages,
}) => {
  // Define columns dynamically based on languages
  const columns: ColumnsType<TranslationTableRow> = [
    {
      title: 'Key',
      dataIndex: 'key',
      key: 'key',
      fixed: 'left',
      width: 200,
      sorter: (a, b) => a.key.localeCompare(b.key), // Sorting by key
    },
    ...languages.map((lang) => ({
      title: lang,
      dataIndex: lang,
      key: lang,
      sorter: (a: any, b: any) => a[lang].localeCompare(b[lang]), // Sorting by language
      // Example filter for each language
      filters: [
        {
          text: 'Show Empty',
          value: 'show_empty',
        },
        {
          text: 'Show Non-Empty',
          value: 'show_non_empty',
        },
      ],
      onFilter: (value: any, record: any) => {
        if (value === 'show_empty') {
          return !record[lang]; // Show rows with empty translations
        }
        if (value === 'show_non_empty') {
          return record[lang] && record[lang].length > 0; // Show rows with non-empty translations
        }
        return true;
      },
    })),
  ];

  return (
    <Table
      columns={columns}
      dataSource={data}
      rowKey="key"
      pagination={{ pageSize: 10 }}
      scroll={{ x: true }}
    />
  );
};

export default TranslationTable;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/setting-locale/translation-table.tsx`.

## Structure Analysis

**Exports** (1): TranslationTable
**Imports** (3): antd, antd/es/table, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `antd/es/table`
- `antd`
- `react`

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

- Potential test files: `web/src/pages/user-setting/setting-locale/translation-table.tsx`, `web/src/pages/user-setting/setting-locale/translation-table.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [translation-table.tsx_kw.md](./translation-table.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.180819*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
