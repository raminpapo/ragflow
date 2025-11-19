#!/usr/bin/env python3
"""
Folder Documentation Generator - Creates index.md, doc.md, and sub.md for each folder
"""

import os
import json
from pathlib import Path
from datetime import datetime
from collections import defaultdict
from typing import Dict, List, Set


class FolderDocGenerator:
    def __init__(self, repo_path: str, docs_path: str):
        self.repo_path = Path(repo_path)
        self.docs_path = Path(docs_path)
        self.folders_processed = 0
        self.docs_created = 0

    def _get_folder_structure(self) -> Dict[str, Dict]:
        """Build folder tree structure"""
        folder_tree = defaultdict(lambda: {'files': [], 'subfolders': set()})

        # Walk through docs directory
        for root, dirs, files in os.walk(self.docs_path):
            rel_root = Path(root).relative_to(self.docs_path)

            if str(rel_root) == '.':
                folder_key = ''
            else:
                folder_key = str(rel_root)

            # Filter out special files
            doc_files = [f for f in files if f.endswith(('_docs.md', '_kw.md'))]
            folder_tree[folder_key]['files'] = doc_files

            # Record subfolders
            for d in dirs:
                if not d.startswith('.'):
                    folder_tree[folder_key]['subfolders'].add(d)

        return dict(folder_tree)

    def _generate_folder_index(self, folder_path: str, structure: Dict) -> str:
        """Generate index.md for a folder"""
        folder_data = structure.get(folder_path, {'files': [], 'subfolders': set()})

        # Determine display name
        if folder_path == '':
            display_name = "Documentation Root"
            actual_path = "/"
        else:
            display_name = folder_path.split('/')[-1]
            actual_path = folder_path

        index_content = f"""# Index: {display_name}

**Path**: `{actual_path}`

## Overview

This folder contains documentation for the `{display_name}` component of the repository.

"""

        # List subfolders
        if folder_data['subfolders']:
            index_content += "## Subfolders\n\n"
            for subfolder in sorted(folder_data['subfolders']):
                subfolder_path = f"{folder_path}/{subfolder}" if folder_path else subfolder
                index_content += f"- [{subfolder}/](./{subfolder}/index.md)\n"
            index_content += "\n"

        # List documentation files
        if folder_data['files']:
            # Group by original file
            file_groups = defaultdict(list)
            for f in folder_data['files']:
                if f.endswith('_docs.md'):
                    base = f[:-8]  # Remove _docs.md
                    file_groups[base].append('docs')
                elif f.endswith('_kw.md'):
                    base = f[:-6]  # Remove _kw.md
                    file_groups[base].append('kw')

            index_content += "## Files Documented\n\n"
            index_content += f"Total files: {len(file_groups)}\n\n"

            for base_name in sorted(file_groups.keys())[:100]:  # Limit to 100 for readability
                types = file_groups[base_name]
                links = []
                if 'docs' in types:
                    links.append(f"[Docs](./{base_name}_docs.md)")
                if 'kw' in types:
                    links.append(f"[Keywords](./{base_name}_kw.md)")

                index_content += f"- **{base_name}**: {' | '.join(links)}\n"

            if len(file_groups) > 100:
                index_content += f"\n... and {len(file_groups) - 100} more files\n"

        index_content += f"\n---\n*Generated: {datetime.now().isoformat()}*\n"

        return index_content

    def _generate_folder_doc(self, folder_path: str, structure: Dict) -> str:
        """Generate doc.md for a folder - narrative context"""
        if folder_path == '':
            display_name = "Repository Root"
            actual_path = "/"
        else:
            display_name = folder_path.split('/')[-1]
            actual_path = folder_path

        # Infer purpose from folder name and structure
        purpose = self._infer_folder_purpose(folder_path, structure)

        doc_content = f"""# Documentation: {display_name}

**Path**: `{actual_path}`

## Purpose & Role

{purpose}

## Contents Overview

"""

        folder_data = structure.get(folder_path, {'files': [], 'subfolders': set()})

        if folder_data['subfolders']:
            doc_content += f"This folder contains {len(folder_data['subfolders'])} subfolder(s):\n"
            for subfolder in sorted(folder_data['subfolders'])[:20]:
                doc_content += f"- `{subfolder}/`\n"

        if folder_data['files']:
            file_count = len([f for f in folder_data['files'] if f.endswith('_docs.md')])
            doc_content += f"\nThis folder documents {file_count} file(s).\n"

        doc_content += "\n## Key Concepts\n\n"
        doc_content += self._extract_key_concepts(folder_path)

        doc_content += "\n## Relationships\n\n"
        doc_content += "This folder interacts with:\n"
        doc_content += self._find_folder_relationships(folder_path, structure)

        doc_content += f"\n---\n*Generated: {datetime.now().isoformat()}*\n"

        return doc_content

    def _infer_folder_purpose(self, folder_path: str, structure: Dict) -> str:
        """Infer folder purpose from name and contents"""
        if folder_path == '':
            return "This is the root of the repository documentation tree. It provides entry points to all documented components."

        folder_name = folder_path.split('/')[-1].lower()

        # Common folder patterns
        purpose_map = {
            'api': 'REST API endpoints and server-side application logic',
            'web': 'Frontend web application code (React/TypeScript)',
            'agent': 'AI agent system components and workflow templates',
            'rag': 'RAG (Retrieval-Augmented Generation) pipeline and processing',
            'graphrag': 'Knowledge graph construction and querying for graph-based RAG',
            'deepdoc': 'Document processing, parsing, OCR, and layout analysis',
            'llm': 'Language model integration and abstractions',
            'sdk': 'Software Development Kits for various languages',
            'test': 'Test suites and testing utilities',
            'tests': 'Test suites and testing utilities',
            'conf': 'Configuration files and settings',
            'config': 'Configuration files and settings',
            'docker': 'Docker containerization and deployment files',
            'docs': 'Documentation and guides',
            'db': 'Database models, migrations, and services',
            'services': 'Business logic services',
            'models': 'Data models and schemas',
            'utils': 'Utility functions and helper modules',
            'helpers': 'Utility functions and helper modules',
            'components': 'UI components (if in web) or modular components',
            'layouts': 'Layout components and templates',
            'pages': 'Page-level components and routes',
            'assets': 'Static assets (images, fonts, styles)',
            'styles': 'Stylesheets and styling utilities',
            'hooks': 'React hooks or lifecycle hooks',
            'store': 'State management (Redux, Zustand, etc.)',
            'constants': 'Constant definitions and enumerations',
            'types': 'Type definitions (TypeScript)',
            'interfaces': 'Interface definitions',
            'templates': 'Templates and boilerplates',
        }

        for keyword, purpose in purpose_map.items():
            if keyword in folder_name:
                return f"This folder contains {purpose}."

        return f"This folder contains components related to {folder_name}."

    def _extract_key_concepts(self, folder_path: str) -> str:
        """Extract key concepts from folder"""
        # This would ideally analyze the actual content
        # For now, provide a template
        return """Key concepts in this folder include:
- Component organization and structure
- Inter-component dependencies
- Configuration and setup
- Usage patterns and best practices

Refer to individual file documentation for detailed information."""

    def _find_folder_relationships(self, folder_path: str, structure: Dict) -> str:
        """Find relationships between folders"""
        relationships = []

        # Parent folder
        if folder_path:
            parent = '/'.join(folder_path.split('/')[:-1]) if '/' in folder_path else ''
            relationships.append(f"- Parent folder: [`{parent or '/'}`](./../index.md)")

        # Sibling folders (if any)
        folder_data = structure.get(folder_path, {})
        if folder_data.get('subfolders'):
            relationships.append(f"- Contains {len(folder_data['subfolders'])} subfolder(s)")

        if not relationships:
            relationships.append("- Standalone folder")

        return '\n'.join(relationships)

    def _generate_folder_sub(self, folder_path: str) -> str:
        """Generate sub.md - merged keywords from all descendant files"""
        # Load all keywords
        keywords_file = self.docs_path / 'all_keywords.json'
        if not keywords_file.exists():
            return "# Keywords Summary\n\nKeywords not yet compiled."

        with open(keywords_file, 'r') as f:
            all_keywords = json.load(f)

        # Filter keywords for this folder
        folder_keywords = {}
        for keyword, instances in all_keywords.items():
            relevant_instances = [
                inst for inst in instances
                if folder_path == '' or inst['file'].startswith(folder_path + '/')
            ]
            if relevant_instances:
                folder_keywords[keyword] = relevant_instances

        if folder_path == '':
            display_name = "Repository Root"
        else:
            display_name = folder_path.split('/')[-1]

        sub_content = f"""# Keyword Summary: {display_name}

**Path**: `{folder_path or '/'}`
**Total Keywords**: {len(folder_keywords)}

## Alphabetical Keyword Index

"""

        # Group by first letter
        by_letter = defaultdict(list)
        for keyword in sorted(folder_keywords.keys(), key=str.lower):
            first_letter = keyword[0].upper() if keyword else 'Other'
            by_letter[first_letter].append(keyword)

        for letter in sorted(by_letter.keys()):
            sub_content += f"\n### {letter}\n\n"
            for keyword in by_letter[letter][:50]:  # Limit per letter
                instances = folder_keywords[keyword]
                sub_content += f"- **{keyword}** ({len(instances)} occurrence(s))"
                if instances:
                    sub_content += f" - in `{instances[0]['file']}`"
                sub_content += "\n"

        sub_content += f"\n---\n*Generated: {datetime.now().isoformat()}*\n"

        return sub_content

    def generate_all_folder_docs(self):
        """Generate documentation for all folders"""
        print("Generating folder-level documentation...")

        structure = self._get_folder_structure()
        print(f"Found {len(structure)} folders to document")

        for folder_path in sorted(structure.keys()):
            try:
                # Determine folder location in docs
                if folder_path == '':
                    folder_dir = self.docs_path
                else:
                    folder_dir = self.docs_path / folder_path

                folder_dir.mkdir(parents=True, exist_ok=True)

                # Generate index.md
                index_content = self._generate_folder_index(folder_path, structure)
                index_path = folder_dir / 'index.md'
                with open(index_path, 'w', encoding='utf-8') as f:
                    f.write(index_content)
                self.docs_created += 1

                # Generate doc.md
                doc_content = self._generate_folder_doc(folder_path, structure)
                doc_path = folder_dir / 'doc.md'
                with open(doc_path, 'w', encoding='utf-8') as f:
                    f.write(doc_content)
                self.docs_created += 1

                # Generate sub.md
                sub_content = self._generate_folder_sub(folder_path)
                sub_path = folder_dir / 'sub.md'
                with open(sub_path, 'w', encoding='utf-8') as f:
                    f.write(sub_content)
                self.docs_created += 1

                self.folders_processed += 1

                if self.folders_processed % 10 == 0:
                    print(f"Processed {self.folders_processed} folders...")

            except Exception as e:
                print(f"Error processing folder {folder_path}: {e}")
                continue

        print(f"\nFolder documentation complete!")
        print(f"Folders processed: {self.folders_processed}")
        print(f"Documentation files created: {self.docs_created}")

        return {
            'folders_processed': self.folders_processed,
            'docs_created': self.docs_created,
        }


if __name__ == '__main__':
    repo_path = '/home/user/ragflow'
    docs_path = '/home/user/ragflow/docs'

    generator = FolderDocGenerator(repo_path, docs_path)
    results = generator.generate_all_folder_docs()

    print("\n=== Folder Documentation Complete ===")
    print(json.dumps(results, indent=2))
