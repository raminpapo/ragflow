# Documentation: infinity_mapping.json

**Path**: `conf/infinity_mapping.json`  
**Lines**: 45  
**Size**: 2811 bytes  
**Type**: .json  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```json
{
	"id": {"type": "varchar", "default": ""},
	"doc_id": {"type": "varchar", "default": ""},
	"kb_id": {"type": "varchar", "default": ""},
	"create_time": {"type": "varchar", "default": ""},
	"create_timestamp_flt": {"type": "float", "default": 0.0},
	"img_id": {"type": "varchar", "default": ""},
	"docnm_kwd": {"type": "varchar", "default": ""},
	"title_tks": {"type": "varchar", "default": "", "analyzer": "whitespace"},
	"title_sm_tks": {"type": "varchar", "default": "", "analyzer": "whitespace"},
	"name_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"important_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"tag_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"important_tks": {"type": "varchar", "default": "", "analyzer": "whitespace"},
	"question_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"question_tks": {"type": "varchar", "default": "", "analyzer": "whitespace"},
	"content_with_weight": {"type": "varchar", "default": ""},
	"content_ltks": {"type": "varchar", "default": "", "analyzer": "whitespace"},
	"content_sm_ltks": {"type": "varchar", "default": "", "analyzer": "whitespace"},
	"authors_tks": {"type": "varchar", "default": "", "analyzer": "whitespace"},
	"authors_sm_tks": {"type": "varchar", "default": "", "analyzer": "whitespace"},
	"page_num_int": {"type": "varchar", "default": ""},
	"top_int": {"type": "varchar", "default": ""},
	"position_int": {"type": "varchar", "default": ""},
	"weight_int": {"type": "integer", "default": 0},
	"weight_flt": {"type": "float", "default": 0.0},
	"rank_int": {"type": "integer", "default": 0},
	"rank_flt": {"type": "float", "default": 0},
	"available_int": {"type": "integer", "default": 1},
	"knowledge_graph_kwd": {"type": "varchar", "default": ""},
	"entities_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"pagerank_fea": {"type": "integer", "default":  0},
	"tag_feas": {"type": "varchar", "default": "", "analyzer": "rankfeatures"},
	"from_entity_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"to_entity_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"entity_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"entity_type_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"source_id": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"n_hop_with_weight": {"type": "varchar", "default": ""},
	"removed_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"doc_type_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"toc_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"},
	"raptor_kwd": {"type": "varchar", "default": "", "analyzer": "whitespace-#"}
}

```

## Overview

JSON configuration file.

**Top-level keys** (42): id, doc_id, kb_id, create_time, create_timestamp_flt, img_id, docnm_kwd, title_tks, title_sm_tks, name_kwd, important_kwd, tag_kwd, important_tks, question_kwd, question_tks, content_with_weight, content_ltks, content_sm_ltks, authors_tks, authors_sm_tks, page_num_int, top_int, position_int, weight_int, weight_flt, rank_int, rank_flt, available_int, knowledge_graph_kwd, entities_kwd

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `conf/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_infinity_mapping.json`, `infinity_mapping_test.json`