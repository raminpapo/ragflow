# File Documentation: schema-inferencer.tsx

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/components/features/schema-inferencer.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,573 bytes (3.49 KB)
- **Lines**: 117
- **Words**: 310
- **Characters**: 3,573
- **Last Modified**: 2025-11-19T02:13:24.417584
- **Extension**: `.tsx`

## Original Source

```tsx
import { Button } from '@/components/ui/button';
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import Editor, { type BeforeMount, type OnMount } from '@monaco-editor/react';
import { Loader2 } from 'lucide-react';
import { useRef, useState } from 'react';
import { useMonacoTheme } from '../../hooks/use-monaco-theme';
import { useTranslation } from '../../hooks/use-translation';
import { createSchemaFromJson } from '../../lib/schema-inference';
import type { JSONSchema } from '../../types/json-schema';

/** @public */
export interface SchemaInferencerProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  onSchemaInferred: (schema: JSONSchema) => void;
}

/** @public */
export function SchemaInferencer({
  open,
  onOpenChange,
  onSchemaInferred,
}: SchemaInferencerProps) {
  const t = useTranslation();
  const [jsonInput, setJsonInput] = useState('');
  const [error, setError] = useState<string | null>(null);
  const editorRef = useRef<Parameters<OnMount>[0] | null>(null);
  const {
    currentTheme,
    defineMonacoThemes,
    configureJsonDefaults,
    defaultEditorOptions,
  } = useMonacoTheme();

  const handleBeforeMount: BeforeMount = (monaco) => {
    defineMonacoThemes(monaco);
    configureJsonDefaults(monaco);
  };

  const handleEditorDidMount: OnMount = (editor) => {
    editorRef.current = editor;
    editor.focus();
  };

  const handleEditorChange = (value: string | undefined) => {
    setJsonInput(value || '');
  };

  const inferSchemaFromJson = () => {
    try {
      const jsonObject = JSON.parse(jsonInput);
      setError(null);

      // Use the schema inference service to create a schema
      const inferredSchema = createSchemaFromJson(jsonObject);

      onSchemaInferred(inferredSchema);
      onOpenChange(false);
    } catch (error) {
      console.error('Invalid JSON input:', error);
      setError(t.inferrerErrorInvalidJson);
    }
  };

  const handleClose = () => {
    setJsonInput('');
    setError(null);
    onOpenChange(false);
  };

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="sm:max-w-4xl max-h-[90vh] flex flex-col jsonjoy">
        <DialogHeader>
          <DialogTitle>{t.inferrerTitle}</DialogTitle>
          <DialogDescription>{t.inferrerDescription}</DialogDescription>
        </DialogHeader>
        <div className="flex-1 min-h-0 py-4 flex flex-col">
          <div className="border rounded-md flex-1 overflow-hidden h-full">
            <Editor
              height="450px"
              defaultLanguage="json"
              value={jsonInput}
              onChange={handleEditorChange}
              beforeMount={handleBeforeMount}
              onMount={handleEditorDidMount}
              options={defaultEditorOptions}
              theme={currentTheme}
              loading={
                <div className="flex items-center justify-center h-full w-full bg-secondary/30">
                  <Loader2 className="h-6 w-6 animate-spin" />
                </div>
              }
            />
          </div>
          {error && <p className="text-sm text-destructive mt-2">{error}</p>}
        </div>
        <DialogFooter>
          <Button type="button" variant="outline" onClick={handleClose}>
            {t.inferrerCancel}
          </Button>
          <Button type="button" onClick={inferSchemaFromJson}>
            {t.inferrerGenerate}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

```

## High-Level Overview

@public

## Structure Analysis

**Exports** (2): interface, SchemaInferencer
**Imports** (8): @/components/ui/button, @monaco-editor/react, lucide-react, react, ../../hooks/use-monaco-theme, ../../hooks/use-translation, ../../lib/schema-inference, ../../types/json-schema

## Detailed Component Breakdown

### Component/Function: `SchemaInferencer`


## Dependencies & Imports

- `../../hooks/use-monaco-theme`
- `../../hooks/use-translation`
- `../../lib/schema-inference`
- `../../types/json-schema`
- `@/components/ui/button`
- `@monaco-editor/react`
- `lucide-react`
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

- Potential test files: `web/src/components/jsonjoy-builder/components/features/schema-inferencer.tsx`, `web/src/components/jsonjoy-builder/components/features/schema-inferencer.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

17 keywords identified. See [schema-inferencer.tsx_kw.md](./schema-inferencer.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.088831*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
