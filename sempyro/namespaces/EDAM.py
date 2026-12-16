# Copyright 2025 Stichting Health-RI
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
from rdflib import URIRef
from rdflib.namespace import DefinedNamespace, Namespace


class EDAM(DefinedNamespace):
    """
    Namespace for the EDAM ontology of bioscientific data analysis and data management.
    """
    has_topic: URIRef  # Relates a resource to a topic that it is about.

    # Vocabulary IRI (RDF identifier), not a network call; https:// would be a different IRI.
    _NS = Namespace("http://edamontology.org/")  # NOSONAR
