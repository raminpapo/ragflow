# File Documentation: edit-mcp-dialog.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/edit-mcp-dialog.tsx`
- **Type**: TypeScript React Component
- **Size**: 5,144 bytes (5.02 KB)
- **Lines**: 179
- **Words**: 421
- **Characters**: 5,144
- **Last Modified**: 2025-11-19T02:13:24.798588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Collapse } from '@/components/collapse';
import { Button, ButtonLoading } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import { useGetMcpServer, useTestMcpServer } from '@/hooks/use-mcp-request';
import { IModalProps } from '@/interfaces/common';
import { IMCPTool, IMCPToolObject } from '@/interfaces/database/mcp';
import { cn } from '@/lib/utils';
import { zodResolver } from '@hookform/resolvers/zod';
import { isEmpty, omit, pick } from 'lodash';
import { RefreshCw } from 'lucide-react';
import {
  MouseEventHandler,
  useCallback,
  useEffect,
  useMemo,
  useState,
} from 'react';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
import {
  EditMcpForm,
  FormId,
  ServerType,
  useBuildFormSchema,
} from './edit-mcp-form';
import { McpToolCard } from './tool-card';

function transferToolToArray(tools: IMCPToolObject) {
  return Object.entries(tools).reduce<IMCPTool[]>((pre, [name, tool]) => {
    pre.push({ ...tool, name });
    return pre;
  }, []);
}

const DefaultValues = {
  name: '',
  server_type: ServerType.SSE,
  url: '',
};

export function EditMcpDialog({
  hideModal,
  loading,
  onOk,
  id,
}: IModalProps<any> & { id: string }) {
  const { t } = useTranslation();
  const {
    testMcpServer,
    data: testData,
    loading: testLoading,
  } = useTestMcpServer();
  const [isTriggeredBySaving, setIsTriggeredBySaving] = useState(false);
  const FormSchema = useBuildFormSchema();
  const [collapseOpen, setCollapseOpen] = useState(true);
  const { data } = useGetMcpServer(id);
  const [fieldChanged, setFieldChanged] = useState(false);

  const tools = useMemo(() => {
    return testData?.data || [];
  }, [testData?.data]);

  const form = useForm<z.infer<typeof FormSchema>>({
    resolver: zodResolver(FormSchema),
    defaultValues: DefaultValues,
  });

  const handleTest: MouseEventHandler<HTMLButtonElement> = useCallback((e) => {
    e.stopPropagation();
    setIsTriggeredBySaving(false);
  }, []);

  const handleSave: MouseEventHandler<HTMLButtonElement> = useCallback(() => {
    setIsTriggeredBySaving(true);
  }, []);

  const handleOk = async (values: z.infer<typeof FormSchema>) => {
    const nextValues = {
      ...omit(values, 'authorization_token'),
      variables: { authorization_token: values.authorization_token },
      headers: { Authorization: 'Bearer ${authorization_token}' },
    };
    if (isTriggeredBySaving) {
      onOk?.(nextValues);
    } else {
      const ret = await testMcpServer(nextValues);
      if (ret.code === 0) {
        setFieldChanged(false);
      }
    }
  };

  useEffect(() => {
    if (!isEmpty(data)) {
      form.reset(pick(data, ['name', 'server_type', 'url']));
    }
  }, [data, form]);

  const nextTools = useMemo(() => {
    return isEmpty(tools)
      ? transferToolToArray(data.variables?.tools || {})
      : tools;
  }, [data.variables?.tools, tools]);

  const disabled = !!!tools?.length || testLoading || fieldChanged;

  return (
    <Dialog open onOpenChange={hideModal}>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>{id ? t('mcp.editMCP') : t('mcp.addMCP')}</DialogTitle>
        </DialogHeader>
        <EditMcpForm
          onOk={handleOk}
          form={form}
          setFieldChanged={setFieldChanged}
        ></EditMcpForm>
        <Card className="bg-transparent">
          <CardContent className="p-3">
            <Collapse
              title={
                <div>
                  {nextTools?.length || 0} {t('mcp.toolsAvailable')}
                </div>
              }
              open={collapseOpen}
              onOpenChange={setCollapseOpen}
              rightContent={
                <Button
                  variant={'transparent'}
                  form={FormId}
                  type="submit"
                  onClick={handleTest}
                  className="border-none p-0 hover:bg-transparent"
                >
                  <RefreshCw
                    className={cn('text-text-secondary', {
                      'animate-spin': testLoading,
                    })}
                  />
                </Button>
              }
            >
              <div className="overflow-auto max-h-80 divide-y bg-bg-card rounded-md px-2.5">
                {nextTools?.map((x) => (
                  <McpToolCard key={x.name} data={x}></McpToolCard>
                ))}
              </div>
            </Collapse>
          </CardContent>
        </Card>
        <DialogFooter>
          <DialogClose asChild>
            <Button variant="outline">{t('common.cancel')}</Button>
          </DialogClose>
          <ButtonLoading
            type="submit"
            form={FormId}
            loading={loading}
            onClick={handleSave}
            disabled={disabled}
          >
            {t('common.save')}
          </ButtonLoading>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/profile-setting/mcp/edit-mcp-dialog.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): EditMcpDialog
**Imports** (14): @/components/collapse, @/components/ui/button, @/components/ui/card, @/hooks/use-mcp-request, @/interfaces/common, @/interfaces/database/mcp, @/lib/utils, @hookform/resolvers/zod, lodash, lucide-react, react-hook-form, react-i18next, zod, ./tool-card

## Detailed Component Breakdown

### Component/Function: `DefaultValues`

### Component/Function: `EditMcpDialog`

### Component/Function: `FormSchema`


## Dependencies & Imports

- `./tool-card`
- `@/components/collapse`
- `@/components/ui/button`
- `@/components/ui/card`
- `@/hooks/use-mcp-request`
- `@/interfaces/common`
- `@/interfaces/database/mcp`
- `@/lib/utils`
- `@hookform/resolvers/zod`
- `lodash`
- `lucide-react`
- `react-hook-form`
- `react-i18next`
- `zod`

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

- Potential test files: `web/src/pages/profile-setting/mcp/edit-mcp-dialog.tsx`, `web/src/pages/profile-setting/mcp/edit-mcp-dialog.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

24 keywords identified. See [edit-mcp-dialog.tsx_kw.md](./edit-mcp-dialog.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.962438*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
