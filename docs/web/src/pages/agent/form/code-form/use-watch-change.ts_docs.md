# Documentation: use-watch-change.ts

**Path**: `web/src/pages/agent/form/code-form/use-watch-change.ts`  
**Lines**: 96  
**Size**: 2610 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { CodeTemplateStrMap, ProgrammingLanguage } from '@/constants/agent';
import { ICodeForm } from '@/interfaces/database/agent';
import { isEmpty } from 'lodash';
import { useCallback, useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
import { FormSchemaType } from './schema';

function convertToObject(list: FormSchemaType['arguments'] = []) {
  return list.reduce<Record<string, string>>((pre, cur) => {
    pre[cur.name] = cur.type;

    return pre;
  }, {});
}

type ArrayOutputs = Extract<FormSchemaType['outputs'], Array<any>>;

type ObjectOutputs = Exclude<FormSchemaType['outputs'], Array<any>>;

function convertOutputsToObject({ lang, outputs }: FormSchemaType) {
  if (lang === ProgrammingLanguage.Python) {
    return (outputs as ArrayOutputs).reduce<ICodeForm['outputs']>(
      (pre, cur) => {
        pre[cur.name] = {
          value: '',
          type: cur.type,
        };

        return pre;
      },
      {},
    );
  }
  const outputsObject = outputs as ObjectOutputs;
  if (isEmpty(outputsObject)) {
    return {};
  }
  return {
    [outputsObject.name]: {
      value: '',
      type: outputsObject.type,
    },
  };
}

export function useWatchFormChange(
  id?: string,
  form?: UseFormReturn<FormSchemaType>,
) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    if (id) {
      values = form?.getValues() || {};
      let nextValues: any = {
        ...values,
        arguments: convertToObject(
          values?.arguments as FormSchemaType['arguments'],
        ),
        outputs: convertOutputsToObject(values as FormSchemaType),
      };

      updateNodeForm(id, nextValues);
    }
  }, [form?.formState.isDirty, id, updateNodeForm, values]);
}

export function useHandleLanguageChange(
  id?: string,
  form?: UseFormReturn<FormSchemaType>,
) {
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  const handleLanguageChange = useCallback(
    (lang: string) => {
      if (id) {
        const script = CodeTemplateStrMap[lang as ProgrammingLanguage];
        form?.setValue('script', script);
        form?.setValue(
          'outputs',
          (lang === ProgrammingLanguage.Python
            ? []
            : {}) as FormSchemaType['outputs'],
        );
        updateNodeForm(id, script, ['script']);
      }
    },
    [form, id, updateNodeForm],
  );

  return handleLanguageChange;
}

```

## Overview

**Imports** (7 total):
```typescript
import { CodeTemplateStrMap, ProgrammingLanguage } from '@/constants/agent';
import { ICodeForm } from '@/interfaces/database/agent';
import { isEmpty } from 'lodash';
import { useCallback, useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import useGraphStore from '../../store';
import { FormSchemaType } from './schema';
```

**Type Definitions** (2): ArrayOutputs, ObjectOutputs

**Functions/Constants** (9): convertToObject, convertOutputsToObject, outputsObject, useWatchFormChange, updateNodeForm, useHandleLanguageChange, updateNodeForm, handleLanguageChange, script


## Detailed Component Walkthrough

### `convertToObject`
**Type**: Function/Component
**Parameters**: `list: FormSchemaType['arguments'] = []`

### `convertOutputsToObject`
**Type**: Function/Component
**Parameters**: `{ lang, outputs }: FormSchemaType`

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `
  id?: string,
  form?: UseFormReturn<FormSchemaType>,
`

### `useHandleLanguageChange`
**Type**: Function/Component
**Parameters**: `
  id?: string,
  form?: UseFormReturn<FormSchemaType>,
`


## Dependencies and Relationships

**External Dependencies** (5): @/constants/agent, @/interfaces/database/agent, lodash, react, react-hook-form
**Relative Imports** (2): ../../store, ./schema

**Related Files in `web/src/pages/agent/form/code-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-change.ts`, `use-watch-change_test.ts`