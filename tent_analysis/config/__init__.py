# Copyright (c) 2026, Battelle Memorial Institute
# All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in
# compliance with the License. You may obtain a copy of the License at
# http://www.apache.org/licenses/LICENSE-2.0 or in the LICENSE file at the root of the repository. See the
# NOTICE file there for the United States Government disclaimer.
#
# Unless required by applicable law or agreed to in writing, software distributed under the License is
# distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and limitations under the License.

"""
Configuration tool: produce, validate, compare and migrate the node configuration files TransactiveNode.configure_node
consumes, on top of TENT's configuration models (tent.config) and their JSON Schema (tent.registry.configuration_schema).
The logic lives here; the CLI (tent-config) and the Streamlit page only call it.
"""
from tent_analysis.config.schema import node_schema, write_schema, variant_for, registered_variants
from tent_analysis.config.documents import load, dump, strip_docs, migrate, placeholders, DOC_KEY, PLACEHOLDER_PREFIX
from tent_analysis.config.checks import Problem, Unchecked, HostKey, Report, validate, validate_structure, validate_semantics, \
    validate_construction, validate_placeholders
from tent_analysis.config.diff import Change, diff_configs
from tent_analysis.config.templates import template, node_template, new, add_entry, template_names, document

__all__ = ['node_schema', 'write_schema', 'variant_for', 'registered_variants', 'load', 'dump', 'strip_docs', 'migrate',
           'DOC_KEY', 'Problem', 'Unchecked', 'HostKey', 'Report', 'validate', 'validate_structure', 'validate_semantics',
           'validate_construction', 'validate_placeholders', 'Change', 'diff_configs', 'template', 'node_template', 'new',
           'add_entry', 'template_names', 'document', 'placeholders', 'PLACEHOLDER_PREFIX']
