# RAGFlow: Comprehensive Repository Book

**Generated**: 2025-11-19T04:09:01.956778Z

---

## Table of Contents

1. [Introduction](#introduction)
2. [Architecture Overview](#architecture)
3. [Backend (API & RAG Engine)](#backend)
4. [Frontend (Web)](#frontend)
5. [Agent System](#agent)
6. [Configuration & Deployment](#config)
7. [Complete Folder Index](#folders)

---

## Introduction {#introduction}


RAGFlow is an open-source RAG (Retrieval-Augmented Generation) engine based on deep
document understanding. This comprehensive book documents the entire codebase,
providing detailed analysis of every module, class, and function.

### Project Statistics

- **Total Files**: 2198
- **Documentation Files Created**: 3395
- **Total Documentation Size**: ~6,028,765 words
- **Repository Fingerprint**: aa94439d2ad573164ae446a7e92a9f9004a6292759cea4056bf6f975be7174c2

---

## Architecture Overview {#architecture}


RAGFlow follows a microservices architecture with the following main components:

### Backend Stack
- **Python 3.10+** with Flask web framework
- **API Layer**: RESTful endpoints in `/api/apps/`
- **Business Logic**: Service layer in `/api/db/services/`
- **Data Models**: SQLAlchemy models in `/api/db/db_models.py`

### RAG Engine
- **Document Processing**: `/rag/deepdoc/` - PDF parsing, OCR, layout analysis
- **LLM Integration**: `/rag/llm/` - Abstraction layer for various LLM providers
- **Retrieval Pipeline**: `/rag/flow/` - Chunking, embedding, and retrieval

### Agent System
- **Workflow Components**: `/agent/component/` - Modular building blocks
- **Tools Integration**: `/agent/tools/` - External API integrations
- **Templates**: `/agent/templates/` - Pre-built workflows

### Frontend
- **React + TypeScript**: Modern web application
- **UmiJS Framework**: Routing and build system
- **Ant Design + shadcn/ui**: Component libraries
- **Tailwind CSS**: Utility-first styling

### Data Stores
- **MySQL**: Primary relational database
- **Elasticsearch/Infinity**: Vector and full-text search
- **Redis**: Caching and session storage
- **MinIO**: Object storage for files

---

## Backend (API & RAG Engine) {#backend}


### API

# Documentation: api

**Path**: `api`

## Purpose

Flask API server and endpoints for the RAGFlow backend. Contains route handlers, business logic services, and database models.

## Key Files

- [`__init__.py`](./__init__.py_docs.md)
- [`constants.py`](./constants.py_docs.md)
- [`ragflow_server.py`](./ragflow_server.py_docs.md)
- [`settings.py`](./settings.py_docs.md)
- [`validation.py`](./validation.py_docs.md)


### RAG

# Documentation: rag

**Path**: `rag`

## Purpose

Core RAG (Retrieval-Augmented Generation) engine components including document processing, LLM integration, and retrieval pipelines.

## Key Files

- [`__init__.py`](./__init__.py_docs.md)
- [`benchmark.py`](./benchmark.py_docs.md)
- [`raptor.py`](./raptor.py_docs.md)
- [`settings.py`](./settings.py_docs.md)


### GRAPHRAG

# Documentation: graphrag

**Path**: `graphrag`

## Purpose

Knowledge graph construction and querying for Graph RAG functionality.

## Key Files

- [`__init__.py`](./__init__.py_docs.md)
- [`entity_resolution.py`](./entity_resolution.py_docs.md)
- [`entity_resolution_prompt.py`](./entity_resolution_prompt.py_docs.md)
- [`query_analyze_prompt.py`](./query_analyze_prompt.py_docs.md)
- [`search.py`](./search.py_docs.md)
- [`utils.py`](./utils.py_docs.md)


### DEEPDOC

# Documentation: deepdoc

**Path**: `deepdoc`

## Purpose

Deep document understanding components for PDF parsing, OCR, and layout analysis.

## Key Files

- [`README.md`](./README.md_docs.md)
- [`README_zh.md`](./README_zh.md_docs.md)
- [`__init__.py`](./__init__.py_docs.md)


---

## Frontend (Web) {#frontend}

# Documentation: web

**Path**: `web`

## Purpose

React/TypeScript frontend application built with UmiJS framework.

## Key Files

- [`README.md`](./README.md_docs.md)
- [`externals.d.ts`](./externals.d.ts_docs.md)
- [`jest-setup.ts`](./jest-setup.ts_docs.md)
- [`jest.config.ts`](./jest.config.ts_docs.md)
- [`package-lock.json`](./package-lock.json_docs.md)
- [`package.json`](./package.json_docs.md)
- [`postcss.config.js`](./postcss.config.js_docs.md)
- [`tailwind.config.js`](./tailwind.config.js_docs.md)
- [`tailwind.css`](./tailwind.css_docs.md)
- [`tsconfig.json`](./tsconfig.json_docs.md)
- [`typings.d.ts`](./typings.d.ts_docs.md)


---

## Agent System {#agent}

# Documentation: agent

**Path**: `agent`

## Purpose

Agent system components for workflow automation, including tools, templates, and component definitions.

## Key Files

- [`__init__.py`](./__init__.py_docs.md)
- [`canvas.py`](./canvas.py_docs.md)
- [`settings.py`](./settings.py_docs.md)


---

## Configuration & Deployment {#config}

# Documentation: docker

**Path**: `docker`

## Purpose

Docker configuration files and deployment scripts.

## Key Files

- [`README.md`](./README.md_docs.md)
- [`docker-compose-CN-oc9.yml`](./docker-compose-CN-oc9.yml_docs.md)
- [`docker-compose-base.yml`](./docker-compose-base.yml_docs.md)
- [`docker-compose-macos.yml`](./docker-compose-macos.yml_docs.md)
- [`docker-compose.yml`](./docker-compose.yml_docs.md)
- [`entrypoint.sh`](./entrypoint.sh_docs.md)
- [`infinity_conf.toml`](./infinity_conf.toml_docs.md)
- [`init.sql`](./init.sql_docs.md)
- [`launch_backend_service.sh`](./launch_backend_service.sh_docs.md)
- [`migration.sh`](./migration.sh_docs.md)
- [`service_conf.yaml.template`](./service_conf.yaml.template_docs.md)


---

## Complete Folder Index {#folders}


For detailed file-by-file documentation, see the folder indexes:

- [.github/ISSUE_TEMPLATE/](.github/ISSUE_TEMPLATE/index.md)
- [.github/](.github/index.md)
- [.github/workflows/](.github/workflows/index.md)
- [admin/client/](admin/client/index.md)
- [admin/](admin/index.md)
- [admin/server/](admin/server/index.md)
- [agent/](agent/index.md)
- [agent/templates/](agent/templates/index.md)
- [agent/test/dsl_examples/](agent/test/dsl_examples/index.md)
- [agent/test/](agent/test/index.md)
- [agentic_reasoning/](agentic_reasoning/index.md)
- [api/apps/auth/](api/apps/auth/index.md)
- [api/apps/](api/apps/index.md)
- [api/common/](api/common/index.md)
- [api/db/](api/db/index.md)
- [api/db/joint_services/](api/db/joint_services/index.md)
- [api/](api/index.md)
- [api/utils/](api/utils/index.md)
- [chat_demo/](chat_demo/index.md)
- [common/data_source/google_drive/](common/data_source/google_drive/index.md)
- [common/data_source/google_util/](common/data_source/google_util/index.md)
- [common/data_source/](common/data_source/index.md)
- [common/data_source/jira/](common/data_source/jira/index.md)
- [common/](common/index.md)
- [conf/](conf/index.md)
- [deepdoc/](deepdoc/index.md)
- [deepdoc/parser/](deepdoc/parser/index.md)
- [deepdoc/parser/resume/entities/](deepdoc/parser/resume/entities/index.md)
- [deepdoc/parser/resume/entities/res/](deepdoc/parser/resume/entities/res/index.md)
- [deepdoc/parser/resume/](deepdoc/parser/resume/index.md)
- [docker/](docker/index.md)
- [docker/nginx/](docker/nginx/index.md)
- [example/http/](example/http/index.md)
- [example/](example/index.md)
- [graphrag/general/](graphrag/general/index.md)
- [graphrag/](graphrag/index.md)
- [graphrag/light/](graphrag/light/index.md)
- [helm/](helm/index.md)
- [helm/templates/](helm/templates/index.md)
- [helm/templates/tests/](helm/templates/tests/index.md)
- [intergrations/chatgpt-on-wechat/](intergrations/chatgpt-on-wechat/index.md)
- [intergrations/chatgpt-on-wechat/plugins/](intergrations/chatgpt-on-wechat/plugins/index.md)
- [intergrations/extension_chrome/assets/](intergrations/extension_chrome/assets/index.md)
- [intergrations/extension_chrome/icons/](intergrations/extension_chrome/icons/index.md)
- [intergrations/extension_chrome/](intergrations/extension_chrome/index.md)
- [intergrations/extension_chrome/styles/](intergrations/extension_chrome/styles/index.md)
- [intergrations/firecrawl/](intergrations/firecrawl/index.md)
- [intergrations/](intergrations/index.md)
- [plugin/](plugin/index.md)
- [rag/app/](rag/app/index.md)
- [rag/flow/extractor/](rag/flow/extractor/index.md)
- [rag/flow/hierarchical_merger/](rag/flow/hierarchical_merger/index.md)
- [rag/flow/](rag/flow/index.md)
- [rag/flow/parser/](rag/flow/parser/index.md)
- [rag/flow/splitter/](rag/flow/splitter/index.md)
- [rag/flow/tests/dsl_examples/](rag/flow/tests/dsl_examples/index.md)
- [rag/flow/tests/](rag/flow/tests/index.md)
- [rag/flow/tokenizer/](rag/flow/tokenizer/index.md)
- [rag/](rag/index.md)
- [rag/nlp/](rag/nlp/index.md)
- [rag/prompts/](rag/prompts/index.md)
- [rag/res/](rag/res/index.md)
- [rag/utils/](rag/utils/index.md)
- [sandbox/asserts/](sandbox/asserts/index.md)
- [sandbox/executor_manager/api/](sandbox/executor_manager/api/index.md)
- [sandbox/executor_manager/core/](sandbox/executor_manager/core/index.md)
- [sandbox/executor_manager/](sandbox/executor_manager/index.md)
- [sandbox/executor_manager/models/](sandbox/executor_manager/models/index.md)
- [sandbox/executor_manager/services/](sandbox/executor_manager/services/index.md)
- [sandbox/executor_manager/utils/](sandbox/executor_manager/utils/index.md)
- [sandbox/](sandbox/index.md)
- [sandbox/sandbox_base_image/](sandbox/sandbox_base_image/index.md)
- [sandbox/sandbox_base_image/nodejs/](sandbox/sandbox_base_image/nodejs/index.md)
- [sandbox/sandbox_base_image/python/](sandbox/sandbox_base_image/python/index.md)
- [sandbox/scripts/](sandbox/scripts/index.md)
- [sdk/](sdk/index.md)
- [sdk/python/](sdk/python/index.md)
- [sdk/python/ragflow_sdk/](sdk/python/ragflow_sdk/index.md)
- [sdk/python/ragflow_sdk/modules/](sdk/python/ragflow_sdk/modules/index.md)
- [sdk/python/test/](sdk/python/test/index.md)
- [sdk/python/test/libs/](sdk/python/test/libs/index.md)
- [sdk/python/test/test_frontend_api/](sdk/python/test/test_frontend_api/index.md)
- [sdk/python/test/test_sdk_api/](sdk/python/test/test_sdk_api/index.md)
- [sdk/python/test/test_sdk_api/test_data/](sdk/python/test/test_sdk_api/test_data/index.md)
- [test/](test/index.md)
- [test/testcases/](test/testcases/index.md)
- [test/testcases/libs/](test/testcases/libs/index.md)
- [web/.husky/](web/.husky/index.md)
- [web/.storybook/](web/.storybook/index.md)
- [web/](web/index.md)
- [web/public/](web/public/index.md)
- [web/public/pdfjs-dist/](web/public/pdfjs-dist/index.md)
- [web/src/assets/icon/](web/src/assets/icon/index.md)
- [web/src/assets/](web/src/assets/index.md)
- [web/src/assets/inter/](web/src/assets/inter/index.md)
- [web/src/assets/svg/chunk-method/](web/src/assets/svg/chunk-method/index.md)
- [web/src/assets/svg/data-flow/](web/src/assets/svg/data-flow/index.md)
- [web/src/assets/svg/data-source/](web/src/assets/svg/data-source/index.md)
- [web/src/assets/svg/file-icon/](web/src/assets/svg/file-icon/index.md)
- [web/src/assets/svg/home-icon/](web/src/assets/svg/home-icon/index.md)
- [web/src/assets/svg/](web/src/assets/svg/index.md)
- [web/src/assets/svg/llm/](web/src/assets/svg/llm/index.md)
- [web/src/components/api-service/chat-api-key-modal/](web/src/components/api-service/chat-api-key-modal/index.md)
- [web/src/components/api-service/chat-overview-modal/](web/src/components/api-service/chat-overview-modal/index.md)
- [web/src/components/api-service/embed-modal/](web/src/components/api-service/embed-modal/index.md)
- [web/src/components/api-service/](web/src/components/api-service/index.md)
- [web/src/components/back-button/](web/src/components/back-button/index.md)
- [web/src/components/canvas/](web/src/components/canvas/index.md)
- [web/src/components/card-singleline-container/](web/src/components/card-singleline-container/index.md)
- [web/src/components/chunk-method-dialog/](web/src/components/chunk-method-dialog/index.md)
- [web/src/components/chunk-method-modal/](web/src/components/chunk-method-modal/index.md)
- [web/src/components/data-pipeline-select/](web/src/components/data-pipeline-select/index.md)
- [web/src/components/edit-tag/](web/src/components/edit-tag/index.md)
- [web/src/components/embed-dialog/](web/src/components/embed-dialog/index.md)
- [web/src/components/empty/](web/src/components/empty/index.md)
- [web/src/components/file-icon/](web/src/components/file-icon/index.md)
- [web/src/components/file-upload-dialog/](web/src/components/file-upload-dialog/index.md)
- [web/src/components/file-upload-modal/](web/src/components/file-upload-modal/index.md)
- [web/src/components/highlight-markdown/](web/src/components/highlight-markdown/index.md)
- [web/src/components/hooks/](web/src/components/hooks/index.md)
- [web/src/components/image/](web/src/components/image/index.md)
- [web/src/components/indented-tree/](web/src/components/indented-tree/index.md)
- [web/src/components/](web/src/components/index.md)
- [web/src/components/jsonjoy-builder/components/features/](web/src/components/jsonjoy-builder/components/features/index.md)
- [web/src/components/jsonjoy-builder/components/](web/src/components/jsonjoy-builder/components/index.md)
- [web/src/components/jsonjoy-builder/components/schema-editor/](web/src/components/jsonjoy-builder/components/schema-editor/index.md)
- [web/src/components/jsonjoy-builder/components/schema-editor/types/](web/src/components/jsonjoy-builder/components/schema-editor/types/index.md)
- [web/src/components/jsonjoy-builder/hooks/](web/src/components/jsonjoy-builder/hooks/index.md)
- [web/src/components/jsonjoy-builder/i18n/](web/src/components/jsonjoy-builder/i18n/index.md)
- [web/src/components/jsonjoy-builder/i18n/locales/](web/src/components/jsonjoy-builder/i18n/locales/index.md)
- [web/src/components/jsonjoy-builder/](web/src/components/jsonjoy-builder/index.md)
- [web/src/components/jsonjoy-builder/lib/](web/src/components/jsonjoy-builder/lib/index.md)
- [web/src/components/jsonjoy-builder/types/](web/src/components/jsonjoy-builder/types/index.md)
- [web/src/components/jsonjoy-builder/utils/](web/src/components/jsonjoy-builder/utils/index.md)
- [web/src/components/line-chart/](web/src/components/line-chart/index.md)
- [web/src/components/list-filter-bar/](web/src/components/list-filter-bar/index.md)
- [web/src/components/llm-select/](web/src/components/llm-select/index.md)
- [web/src/components/llm-setting-items/](web/src/components/llm-setting-items/index.md)
- [web/src/components/message-input/](web/src/components/message-input/index.md)
- [web/src/components/message-item/](web/src/components/message-item/index.md)
- [web/src/components/metadata-filter/](web/src/components/metadata-filter/index.md)
- [web/src/components/next-markdown-content/](web/src/components/next-markdown-content/index.md)
- [web/src/components/next-message-item/](web/src/components/next-message-item/index.md)
- [web/src/components/operate-dropdown/](web/src/components/operate-dropdown/index.md)
- [web/src/components/originui/calendar/](web/src/components/originui/calendar/index.md)
- [web/src/components/originui/](web/src/components/originui/index.md)
- [web/src/components/parse-configuration/](web/src/components/parse-configuration/index.md)
- [web/src/components/pdf-drawer/](web/src/components/pdf-drawer/index.md)
- [web/src/components/pdf-previewer/](web/src/components/pdf-previewer/index.md)
- [web/src/components/prompt-editor/](web/src/components/prompt-editor/index.md)
- [web/src/components/rename-dialog/](web/src/components/rename-dialog/index.md)
- [web/src/components/rename-modal/](web/src/components/rename-modal/index.md)
- [web/src/components/retrieval-documents/](web/src/components/retrieval-documents/index.md)
- [web/src/components/similarity-slider/](web/src/components/similarity-slider/index.md)
- [web/src/components/ui/](web/src/components/ui/index.md)
- [web/src/components/ui/modal/](web/src/components/ui/modal/index.md)
- [web/src/components/xyflow/](web/src/components/xyflow/index.md)
- [web/src/constants/](web/src/constants/index.md)
- [web/src/hooks/__tests__/](web/src/hooks/__tests__/index.md)
- [web/src/hooks/](web/src/hooks/index.md)
- [web/src/hooks/logic-hooks/](web/src/hooks/logic-hooks/index.md)
- [web/src/icons/](web/src/icons/index.md)
- [web/src/](web/src/index.md)
- [web/src/interfaces/database/](web/src/interfaces/database/index.md)
- [web/src/interfaces/](web/src/interfaces/index.md)
- [web/src/interfaces/request/](web/src/interfaces/request/index.md)
- [web/src/layouts/components/header/](web/src/layouts/components/header/index.md)
- [web/src/layouts/components/](web/src/layouts/components/index.md)
- [web/src/layouts/components/right-toolbar/](web/src/layouts/components/right-toolbar/index.md)
- [web/src/layouts/components/user/](web/src/layouts/components/user/index.md)
- [web/src/layouts/](web/src/layouts/index.md)
- [web/src/less/](web/src/less/index.md)
- [web/src/lib/](web/src/lib/index.md)
- [web/src/locales/](web/src/locales/index.md)
- [web/src/pages/add-knowledge/components/](web/src/pages/add-knowledge/components/index.md)
- [web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-card/](web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-card/index.md)
- [web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/](web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/index.md)
- [web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-toolbar/](web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-toolbar/index.md)
- [web/src/pages/add-knowledge/components/knowledge-chunk/components/document-preview/](web/src/pages/add-knowledge/components/knowledge-chunk/components/document-preview/index.md)
- [web/src/pages/add-knowledge/components/knowledge-chunk/components/](web/src/pages/add-knowledge/components/knowledge-chunk/components/index.md)
- [web/src/pages/add-knowledge/components/knowledge-chunk/](web/src/pages/add-knowledge/components/knowledge-chunk/index.md)
- [web/src/pages/add-knowledge/components/knowledge-dataset/](web/src/pages/add-knowledge/components/knowledge-dataset/index.md)
- [web/src/pages/add-knowledge/components/knowledge-file/](web/src/pages/add-knowledge/components/knowledge-file/index.md)
- [web/src/pages/add-knowledge/components/knowledge-file/parsing-action-cell/](web/src/pages/add-knowledge/components/knowledge-file/parsing-action-cell/index.md)
- [web/src/pages/add-knowledge/components/knowledge-file/parsing-status-cell/](web/src/pages/add-knowledge/components/knowledge-file/parsing-status-cell/index.md)
- [web/src/pages/add-knowledge/components/knowledge-file/rename-modal/](web/src/pages/add-knowledge/components/knowledge-file/rename-modal/index.md)
- [web/src/pages/add-knowledge/components/knowledge-file/set-meta-modal/](web/src/pages/add-knowledge/components/knowledge-file/set-meta-modal/index.md)
- [web/src/pages/add-knowledge/components/knowledge-graph/](web/src/pages/add-knowledge/components/knowledge-graph/index.md)
- [web/src/pages/add-knowledge/components/knowledge-setting/configuration/](web/src/pages/add-knowledge/components/knowledge-setting/configuration/index.md)
- [web/src/pages/add-knowledge/components/knowledge-setting/](web/src/pages/add-knowledge/components/knowledge-setting/index.md)
- [web/src/pages/add-knowledge/components/knowledge-setting/tag-table/](web/src/pages/add-knowledge/components/knowledge-setting/tag-table/index.md)
- [web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/](web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/index.md)
- [web/src/pages/add-knowledge/components/knowledge-sidebar/](web/src/pages/add-knowledge/components/knowledge-sidebar/index.md)
- [web/src/pages/add-knowledge/components/knowledge-testing/](web/src/pages/add-knowledge/components/knowledge-testing/index.md)
- [web/src/pages/add-knowledge/components/knowledge-testing/testing-control/](web/src/pages/add-knowledge/components/knowledge-testing/testing-control/index.md)
- [web/src/pages/add-knowledge/components/knowledge-testing/testing-result/](web/src/pages/add-knowledge/components/knowledge-testing/testing-result/index.md)
- [web/src/pages/add-knowledge/](web/src/pages/add-knowledge/index.md)
- [web/src/pages/admin/components/](web/src/pages/admin/components/index.md)
- [web/src/pages/admin/forms/](web/src/pages/admin/forms/index.md)
- [web/src/pages/admin/](web/src/pages/admin/index.md)
- [web/src/pages/admin/layouts/](web/src/pages/admin/layouts/index.md)
- [web/src/pages/admin/wrappers/](web/src/pages/admin/wrappers/index.md)
- [web/src/pages/agent/canvas/context-menu/](web/src/pages/agent/canvas/context-menu/index.md)
- [web/src/pages/agent/canvas/edge/](web/src/pages/agent/canvas/edge/index.md)
- [web/src/pages/agent/canvas/](web/src/pages/agent/canvas/index.md)
- [web/src/pages/agent/canvas/node/dropdown/](web/src/pages/agent/canvas/node/dropdown/index.md)
- [web/src/pages/agent/canvas/node/](web/src/pages/agent/canvas/node/index.md)
- [web/src/pages/agent/canvas/node/note-node/](web/src/pages/agent/canvas/node/note-node/index.md)
- [web/src/pages/agent/chat/](web/src/pages/agent/chat/index.md)
- [web/src/pages/agent/constant/](web/src/pages/agent/constant/index.md)
- [web/src/pages/agent/debug-content/](web/src/pages/agent/debug-content/index.md)
- [web/src/pages/agent/form/agent-form/](web/src/pages/agent/form/agent-form/index.md)
- [web/src/pages/agent/form/agent-form/tool-popover/](web/src/pages/agent/form/agent-form/tool-popover/index.md)
- [web/src/pages/agent/form/akshare-form/](web/src/pages/agent/form/akshare-form/index.md)
- [web/src/pages/agent/form/arxiv-form/](web/src/pages/agent/form/arxiv-form/index.md)
- [web/src/pages/agent/form/begin-form/](web/src/pages/agent/form/begin-form/index.md)
- [web/src/pages/agent/form/bing-form/](web/src/pages/agent/form/bing-form/index.md)
- [web/src/pages/agent/form/categorize-form/](web/src/pages/agent/form/categorize-form/index.md)
- [web/src/pages/agent/form/code-form/](web/src/pages/agent/form/code-form/index.md)
- [web/src/pages/agent/form/components/](web/src/pages/agent/form/components/index.md)
- [web/src/pages/agent/form/components/prompt-editor/](web/src/pages/agent/form/components/prompt-editor/index.md)
- [web/src/pages/agent/form/crawler-form/](web/src/pages/agent/form/crawler-form/index.md)
- [web/src/pages/agent/form/data-operations-form/](web/src/pages/agent/form/data-operations-form/index.md)
- [web/src/pages/agent/form/duckduckgo-form/](web/src/pages/agent/form/duckduckgo-form/index.md)
- [web/src/pages/agent/form/email-form/](web/src/pages/agent/form/email-form/index.md)
- [web/src/pages/agent/form/exesql-form/](web/src/pages/agent/form/exesql-form/index.md)
- [web/src/pages/agent/form/extractor-form/](web/src/pages/agent/form/extractor-form/index.md)
- [web/src/pages/agent/form/github-form/](web/src/pages/agent/form/github-form/index.md)
- [web/src/pages/agent/form/google-form/](web/src/pages/agent/form/google-form/index.md)
- [web/src/pages/agent/form/google-scholar-form/](web/src/pages/agent/form/google-scholar-form/index.md)
- [web/src/pages/agent/form/hierarchical-merger-form/](web/src/pages/agent/form/hierarchical-merger-form/index.md)
- [web/src/pages/agent/form/](web/src/pages/agent/form/index.md)
- [web/src/pages/agent/form/invoke-form/](web/src/pages/agent/form/invoke-form/index.md)
- [web/src/pages/agent/form/iteration-form/](web/src/pages/agent/form/iteration-form/index.md)
- [web/src/pages/agent/form/iteration-start-from/](web/src/pages/agent/form/iteration-start-from/index.md)
- [web/src/pages/agent/form/jin10-form/](web/src/pages/agent/form/jin10-form/index.md)
- [web/src/pages/agent/form/keyword-extract-form/](web/src/pages/agent/form/keyword-extract-form/index.md)
- [web/src/pages/agent/form/list-operations-form/](web/src/pages/agent/form/list-operations-form/index.md)
- [web/src/pages/agent/form/message-form/](web/src/pages/agent/form/message-form/index.md)
- [web/src/pages/agent/form/parser-form/](web/src/pages/agent/form/parser-form/index.md)
- [web/src/pages/agent/form/pubmed-form/](web/src/pages/agent/form/pubmed-form/index.md)
- [web/src/pages/agent/form/qweather-form/](web/src/pages/agent/form/qweather-form/index.md)
- [web/src/pages/agent/form/relevant-form/](web/src/pages/agent/form/relevant-form/index.md)
- [web/src/pages/agent/form/retrieval-form/](web/src/pages/agent/form/retrieval-form/index.md)
- [web/src/pages/agent/form/rewrite-question-form/](web/src/pages/agent/form/rewrite-question-form/index.md)
- [web/src/pages/agent/form/searxng-form/](web/src/pages/agent/form/searxng-form/index.md)
- [web/src/pages/agent/form/splitter-form/](web/src/pages/agent/form/splitter-form/index.md)
- [web/src/pages/agent/form/string-transform-form/](web/src/pages/agent/form/string-transform-form/index.md)
- [web/src/pages/agent/form/switch-form/](web/src/pages/agent/form/switch-form/index.md)
- [web/src/pages/agent/form/tavily-extract-form/](web/src/pages/agent/form/tavily-extract-form/index.md)
- [web/src/pages/agent/form/tavily-form/](web/src/pages/agent/form/tavily-form/index.md)
- [web/src/pages/agent/form/tokenizer-form/](web/src/pages/agent/form/tokenizer-form/index.md)
- [web/src/pages/agent/form/tool-form/arxiv-form/](web/src/pages/agent/form/tool-form/arxiv-form/index.md)
- [web/src/pages/agent/form/tool-form/bing-form/](web/src/pages/agent/form/tool-form/bing-form/index.md)
- [web/src/pages/agent/form/tool-form/crawler-form/](web/src/pages/agent/form/tool-form/crawler-form/index.md)
- [web/src/pages/agent/form/tool-form/duckduckgo-form/](web/src/pages/agent/form/tool-form/duckduckgo-form/index.md)
- [web/src/pages/agent/form/tool-form/email-form/](web/src/pages/agent/form/tool-form/email-form/index.md)
- [web/src/pages/agent/form/tool-form/exesql-form/](web/src/pages/agent/form/tool-form/exesql-form/index.md)
- [web/src/pages/agent/form/tool-form/github-form/](web/src/pages/agent/form/tool-form/github-form/index.md)
- [web/src/pages/agent/form/tool-form/google-form/](web/src/pages/agent/form/tool-form/google-form/index.md)
- [web/src/pages/agent/form/tool-form/google-scholar-form/](web/src/pages/agent/form/tool-form/google-scholar-form/index.md)
- [web/src/pages/agent/form/tool-form/](web/src/pages/agent/form/tool-form/index.md)
- [web/src/pages/agent/form/tool-form/mcp-form/](web/src/pages/agent/form/tool-form/mcp-form/index.md)
- [web/src/pages/agent/form/tool-form/pubmed-form/](web/src/pages/agent/form/tool-form/pubmed-form/index.md)
- [web/src/pages/agent/form/tool-form/retrieval-form/](web/src/pages/agent/form/tool-form/retrieval-form/index.md)
- [web/src/pages/agent/form/tool-form/searxng-form/](web/src/pages/agent/form/tool-form/searxng-form/index.md)
- [web/src/pages/agent/form/tool-form/tavily-form/](web/src/pages/agent/form/tool-form/tavily-form/index.md)
- [web/src/pages/agent/form/tool-form/wencai-form/](web/src/pages/agent/form/tool-form/wencai-form/index.md)
- [web/src/pages/agent/form/tool-form/wikipedia-form/](web/src/pages/agent/form/tool-form/wikipedia-form/index.md)
- [web/src/pages/agent/form/tool-form/yahoo-finance-form/](web/src/pages/agent/form/tool-form/yahoo-finance-form/index.md)
- [web/src/pages/agent/form/tushare-form/](web/src/pages/agent/form/tushare-form/index.md)
- [web/src/pages/agent/form/user-fill-up-form/](web/src/pages/agent/form/user-fill-up-form/index.md)
- [web/src/pages/agent/form/variable-aggregator-form/](web/src/pages/agent/form/variable-aggregator-form/index.md)
- [web/src/pages/agent/form/variable-assigner-form/](web/src/pages/agent/form/variable-assigner-form/index.md)
- [web/src/pages/agent/form/wencai-form/](web/src/pages/agent/form/wencai-form/index.md)
- [web/src/pages/agent/form/wikipedia-form/](web/src/pages/agent/form/wikipedia-form/index.md)
- [web/src/pages/agent/form/yahoo-finance-form/](web/src/pages/agent/form/yahoo-finance-form/index.md)
- [web/src/pages/agent/form-sheet/](web/src/pages/agent/form-sheet/index.md)
- [web/src/pages/agent/form-sheet/single-debug-sheet/](web/src/pages/agent/form-sheet/single-debug-sheet/index.md)
- [web/src/pages/agent/gobal-variable-sheet/component/](web/src/pages/agent/gobal-variable-sheet/component/index.md)
- [web/src/pages/agent/gobal-variable-sheet/hooks/](web/src/pages/agent/gobal-variable-sheet/hooks/index.md)
- [web/src/pages/agent/gobal-variable-sheet/](web/src/pages/agent/gobal-variable-sheet/index.md)
- [web/src/pages/agent/hooks/](web/src/pages/agent/hooks/index.md)
- [web/src/pages/agent/](web/src/pages/agent/index.md)
- [web/src/pages/agent/log-sheet/](web/src/pages/agent/log-sheet/index.md)
- [web/src/pages/agent/pipeline-log-sheet/](web/src/pages/agent/pipeline-log-sheet/index.md)
- [web/src/pages/agent/pipeline-run-sheet/](web/src/pages/agent/pipeline-run-sheet/index.md)
- [web/src/pages/agent/run-sheet/](web/src/pages/agent/run-sheet/index.md)
- [web/src/pages/agent/setting-dialog/](web/src/pages/agent/setting-dialog/index.md)
- [web/src/pages/agent/share/](web/src/pages/agent/share/index.md)
- [web/src/pages/agent/utils/](web/src/pages/agent/utils/index.md)
- [web/src/pages/agent/version-dialog/](web/src/pages/agent/version-dialog/index.md)
- [web/src/pages/agents/hooks/](web/src/pages/agents/hooks/index.md)
- [web/src/pages/agents/](web/src/pages/agents/index.md)
- [web/src/pages/agents/upload-agent-dialog/](web/src/pages/agents/upload-agent-dialog/index.md)
- [web/src/pages/chat/chat-configuration-modal/](web/src/pages/chat/chat-configuration-modal/index.md)
- [web/src/pages/chat/chat-container/](web/src/pages/chat/chat-container/index.md)
- [web/src/pages/chat/chat-id-modal/](web/src/pages/chat/chat-id-modal/index.md)
- [web/src/pages/chat/](web/src/pages/chat/index.md)
- [web/src/pages/chat/markdown-content/](web/src/pages/chat/markdown-content/index.md)
- [web/src/pages/chat/share/](web/src/pages/chat/share/index.md)
- [web/src/pages/chunk/chunk-result/](web/src/pages/chunk/chunk-result/index.md)
- [web/src/pages/chunk/](web/src/pages/chunk/index.md)
- [web/src/pages/chunk/parsed-result/add-knowledge/components/](web/src/pages/chunk/parsed-result/add-knowledge/components/index.md)
- [web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-card/](web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-card/index.md)
- [web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/](web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/index.md)
- [web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-result-bar/](web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-result-bar/index.md)
- [web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-toolbar/](web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-toolbar/index.md)
- [web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/](web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/document-preview/index.md)
- [web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/](web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/index.md)
- [web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/](web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/index.md)
- [web/src/pages/chunk/parsed-result/add-knowledge/](web/src/pages/chunk/parsed-result/add-knowledge/index.md)
- [web/src/pages/chunk/parsed-result/](web/src/pages/chunk/parsed-result/index.md)
- [web/src/pages/chunk/result-view/](web/src/pages/chunk/result-view/index.md)
- [web/src/pages/data-flow/form/](web/src/pages/data-flow/form/index.md)
- [web/src/pages/data-flow/form/parser-form/](web/src/pages/data-flow/form/parser-form/index.md)
- [web/src/pages/data-flow/](web/src/pages/data-flow/index.md)
- [web/src/pages/data-flows/](web/src/pages/data-flows/index.md)
- [web/src/pages/dataflow-result/components/chunk-card/](web/src/pages/dataflow-result/components/chunk-card/index.md)
- [web/src/pages/dataflow-result/components/chunk-creating-modal/](web/src/pages/dataflow-result/components/chunk-creating-modal/index.md)
- [web/src/pages/dataflow-result/components/chunk-result-bar/](web/src/pages/dataflow-result/components/chunk-result-bar/index.md)
- [web/src/pages/dataflow-result/components/chunk-toolbar/](web/src/pages/dataflow-result/components/chunk-toolbar/index.md)
- [web/src/pages/dataflow-result/components/document-preview/](web/src/pages/dataflow-result/components/document-preview/index.md)
- [web/src/pages/dataflow-result/components/](web/src/pages/dataflow-result/components/index.md)
- [web/src/pages/dataflow-result/components/parse-editer/](web/src/pages/dataflow-result/components/parse-editer/index.md)
- [web/src/pages/dataflow-result/components/rerun-button/](web/src/pages/dataflow-result/components/rerun-button/index.md)
- [web/src/pages/dataflow-result/components/time-line/](web/src/pages/dataflow-result/components/time-line/index.md)
- [web/src/pages/dataflow-result/](web/src/pages/dataflow-result/index.md)
- [web/src/pages/dataset/dataset/generate-button/](web/src/pages/dataset/dataset/generate-button/index.md)
- [web/src/pages/dataset/dataset/](web/src/pages/dataset/dataset/index.md)
- [web/src/pages/dataset/dataset-overview/](web/src/pages/dataset/dataset-overview/index.md)
- [web/src/pages/dataset/dataset-setting/components/](web/src/pages/dataset/dataset-setting/components/index.md)
- [web/src/pages/dataset/dataset-setting/configuration/](web/src/pages/dataset/dataset-setting/configuration/index.md)
- [web/src/pages/dataset/dataset-setting/](web/src/pages/dataset/dataset-setting/index.md)
- [web/src/pages/dataset/dataset-setting/tag-table/](web/src/pages/dataset/dataset-setting/tag-table/index.md)
- [web/src/pages/dataset/dataset-setting/tag-table/rename-dialog/](web/src/pages/dataset/dataset-setting/tag-table/rename-dialog/index.md)
- [web/src/pages/dataset/](web/src/pages/dataset/index.md)
- [web/src/pages/dataset/knowledge-graph/](web/src/pages/dataset/knowledge-graph/index.md)
- [web/src/pages/dataset/sidebar/](web/src/pages/dataset/sidebar/index.md)
- [web/src/pages/dataset/testing/](web/src/pages/dataset/testing/index.md)
- [web/src/pages/datasets/](web/src/pages/datasets/index.md)
- [web/src/pages/document-viewer/docx/](web/src/pages/document-viewer/docx/index.md)
- [web/src/pages/document-viewer/excel/](web/src/pages/document-viewer/excel/index.md)
- [web/src/pages/document-viewer/file-error/](web/src/pages/document-viewer/file-error/index.md)
- [web/src/pages/document-viewer/image/](web/src/pages/document-viewer/image/index.md)
- [web/src/pages/document-viewer/](web/src/pages/document-viewer/index.md)
- [web/src/pages/document-viewer/md/](web/src/pages/document-viewer/md/index.md)
- [web/src/pages/document-viewer/pdf/](web/src/pages/document-viewer/pdf/index.md)
- [web/src/pages/document-viewer/text/](web/src/pages/document-viewer/text/index.md)
- [web/src/pages/file-manager/action-cell/](web/src/pages/file-manager/action-cell/index.md)
- [web/src/pages/file-manager/connect-to-knowledge-modal/](web/src/pages/file-manager/connect-to-knowledge-modal/index.md)
- [web/src/pages/file-manager/folder-create-modal/](web/src/pages/file-manager/folder-create-modal/index.md)
- [web/src/pages/file-manager/](web/src/pages/file-manager/index.md)
- [web/src/pages/file-manager/move-file-modal/](web/src/pages/file-manager/move-file-modal/index.md)
- [web/src/pages/files/create-folder-dialog/](web/src/pages/files/create-folder-dialog/index.md)
- [web/src/pages/files/](web/src/pages/files/index.md)
- [web/src/pages/home/](web/src/pages/home/index.md)
- [web/src/pages/](web/src/pages/index.md)
- [web/src/pages/knowledge/](web/src/pages/knowledge/index.md)
- [web/src/pages/knowledge/knowledge-card/](web/src/pages/knowledge/knowledge-card/index.md)
- [web/src/pages/knowledge/knowledge-creating-modal/](web/src/pages/knowledge/knowledge-creating-modal/index.md)
- [web/src/pages/login-next/](web/src/pages/login-next/index.md)
- [web/src/pages/next-chats/chat/app-settings/](web/src/pages/next-chats/chat/app-settings/index.md)
- [web/src/pages/next-chats/chat/chat-box/](web/src/pages/next-chats/chat/chat-box/index.md)
- [web/src/pages/next-chats/chat/](web/src/pages/next-chats/chat/index.md)
- [web/src/pages/next-chats/hooks/](web/src/pages/next-chats/hooks/index.md)
- [web/src/pages/next-chats/](web/src/pages/next-chats/index.md)
- [web/src/pages/next-chats/share/](web/src/pages/next-chats/share/index.md)
- [web/src/pages/next-chats/widget/](web/src/pages/next-chats/widget/index.md)
- [web/src/pages/next-search/document-preview-modal/](web/src/pages/next-search/document-preview-modal/index.md)
- [web/src/pages/next-search/highlight-markdown/](web/src/pages/next-search/highlight-markdown/index.md)
- [web/src/pages/next-search/](web/src/pages/next-search/index.md)
- [web/src/pages/next-search/markdown-content/](web/src/pages/next-search/markdown-content/index.md)
- [web/src/pages/next-search/retrieval-documents/](web/src/pages/next-search/retrieval-documents/index.md)
- [web/src/pages/next-search/share/](web/src/pages/next-search/share/index.md)
- [web/src/pages/next-searches/](web/src/pages/next-searches/index.md)
- [web/src/pages/profile-setting/](web/src/pages/profile-setting/index.md)
- [web/src/pages/profile-setting/mcp/import-mcp-dialog/](web/src/pages/profile-setting/mcp/import-mcp-dialog/index.md)
- [web/src/pages/profile-setting/mcp/](web/src/pages/profile-setting/mcp/index.md)
- [web/src/pages/profile-setting/model/](web/src/pages/profile-setting/model/index.md)
- [web/src/pages/profile-setting/plan/](web/src/pages/profile-setting/plan/index.md)
- [web/src/pages/profile-setting/profile/hooks/](web/src/pages/profile-setting/profile/hooks/index.md)
- [web/src/pages/profile-setting/profile/](web/src/pages/profile-setting/profile/index.md)
- [web/src/pages/profile-setting/prompt/](web/src/pages/profile-setting/prompt/index.md)
- [web/src/pages/profile-setting/sidebar/](web/src/pages/profile-setting/sidebar/index.md)
- [web/src/pages/profile-setting/team/](web/src/pages/profile-setting/team/index.md)
- [web/src/pages/search/](web/src/pages/search/index.md)
- [web/src/pages/user-setting/components/](web/src/pages/user-setting/components/index.md)
- [web/src/pages/user-setting/components/setting-title/](web/src/pages/user-setting/components/setting-title/index.md)
- [web/src/pages/user-setting/components/user-setting-header/](web/src/pages/user-setting/components/user-setting-header/index.md)
- [web/src/pages/user-setting/data-source/component/](web/src/pages/user-setting/data-source/component/index.md)
- [web/src/pages/user-setting/data-source/data-source-detail-page/](web/src/pages/user-setting/data-source/data-source-detail-page/index.md)
- [web/src/pages/user-setting/data-source/](web/src/pages/user-setting/data-source/index.md)
- [web/src/pages/user-setting/](web/src/pages/user-setting/index.md)
- [web/src/pages/user-setting/mcp/import-mcp-dialog/](web/src/pages/user-setting/mcp/import-mcp-dialog/index.md)
- [web/src/pages/user-setting/mcp/](web/src/pages/user-setting/mcp/index.md)
- [web/src/pages/user-setting/profile/hooks/](web/src/pages/user-setting/profile/hooks/index.md)
- [web/src/pages/user-setting/profile/](web/src/pages/user-setting/profile/index.md)
- [web/src/pages/user-setting/setting-api/](web/src/pages/user-setting/setting-api/index.md)
- [web/src/pages/user-setting/setting-locale/](web/src/pages/user-setting/setting-locale/index.md)
- [web/src/pages/user-setting/setting-model/components/](web/src/pages/user-setting/setting-model/components/index.md)
- [web/src/pages/user-setting/setting-model/](web/src/pages/user-setting/setting-model/index.md)
- [web/src/pages/user-setting/setting-model/langfuse/](web/src/pages/user-setting/setting-model/langfuse/index.md)
- [web/src/pages/user-setting/setting-model/modal/api-key-modal/](web/src/pages/user-setting/setting-model/modal/api-key-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/azure-openai-modal/](web/src/pages/user-setting/setting-model/modal/azure-openai-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/bedrock-modal/](web/src/pages/user-setting/setting-model/modal/bedrock-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/fish-audio-modal/](web/src/pages/user-setting/setting-model/modal/fish-audio-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/google-modal/](web/src/pages/user-setting/setting-model/modal/google-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/hunyuan-modal/](web/src/pages/user-setting/setting-model/modal/hunyuan-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/](web/src/pages/user-setting/setting-model/modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/next-tencent-modal/](web/src/pages/user-setting/setting-model/modal/next-tencent-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/ollama-modal/](web/src/pages/user-setting/setting-model/modal/ollama-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/spark-modal/](web/src/pages/user-setting/setting-model/modal/spark-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/system-model-setting-modal/](web/src/pages/user-setting/setting-model/modal/system-model-setting-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/volcengine-modal/](web/src/pages/user-setting/setting-model/modal/volcengine-modal/index.md)
- [web/src/pages/user-setting/setting-model/modal/yiyan-modal/](web/src/pages/user-setting/setting-model/modal/yiyan-modal/index.md)
- [web/src/pages/user-setting/setting-team/](web/src/pages/user-setting/setting-team/index.md)
- [web/src/pages/user-setting/sidebar/](web/src/pages/user-setting/sidebar/index.md)
- [web/src/services/](web/src/services/index.md)
- [web/src/stories/assets/](web/src/stories/assets/index.md)
- [web/src/stories/](web/src/stories/index.md)
- [web/src/theme/](web/src/theme/index.md)
- [web/src/utils/](web/src/utils/index.md)
- [web/src/wrappers/](web/src/wrappers/index.md)