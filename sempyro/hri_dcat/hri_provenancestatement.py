# Copyright 2024 Stichting Health-RI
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
from pathlib import Path
from typing import List, Union

from pydantic import ConfigDict, Field
from rdflib.namespace import DCTERMS, RDFS

from sempyro import LiteralField, RDFModel


class HRIProvenanceStatement(RDFModel):
    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": [
                "https://www.dublincore.org/specifications/dublin-core/dcmi-terms/",
                "https://health-ri.atlassian.net/wiki/spaces/FSD/pages/121110529/Core+Metadata+Schema+Specification",
                "https://w3id.org/health-ri/metadata/docs",
            ],
            "$namespace": str(DCTERMS),
            "$IRI": DCTERMS.ProvenanceStatement,
            "$prefix": "dct",
        },
    )

    label: List[Union[str, LiteralField]] = Field(
        description="In this context, the definition should be considered as: A textual statement describing the "
                    "provenance of the Dataset, including information about its origin, history, or activities "
                    "involved in its creation or modification.",
        json_schema_extra={
            "rdf_term": RDFS.label,
            "rdf_type": "rdfs_literal",
        },
    )


if __name__ == "__main__":
    json_models_folder = Path(Path(__file__).parents[2].resolve(), "models", "hri_dcat")
    HRIProvenanceStatement.save_schema_to_file(
        path=Path(json_models_folder, "HRIProvenanceStatement.json"), file_format="json"
    )
    HRIProvenanceStatement.save_schema_to_file(
        path=Path(json_models_folder, "HRIProvenanceStatement.yaml"), file_format="yaml"
    )
