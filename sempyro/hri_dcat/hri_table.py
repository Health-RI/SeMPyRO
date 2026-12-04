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
from typing import List, Optional, Union

from pydantic import AnyHttpUrl, ConfigDict, Field
from rdflib.namespace import CSVW, DCAT, DCTERMS

from sempyro import LiteralField, RDFModel
from sempyro.hri_dcat.hri_column import HRIColumn


class HRITable(RDFModel):
    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": [
                "https://www.w3.org/ns/csvw",
                "https://health-ri.atlassian.net/wiki/spaces/FSD/pages/121110529/Core+Metadata+Schema+Specification",
                "https://w3id.org/health-ri/metadata/docs",
            ],
            "$namespace": str(CSVW),
            "$IRI": CSVW.Table,
            "$prefix": "csvw",
        },
    )

    url: Optional[AnyHttpUrl] = Field(
        default=None,
        description="The URL of the CSV file to which this table refers.",
        json_schema_extra={
            "rdf_term": CSVW.url,
            "rdf_type": "uri",
        },
    )
    title: List[Union[str, LiteralField]] = Field(
        description="Table title.",
        json_schema_extra={
            "rdf_term": DCTERMS.title,
            "rdf_type": "rdfs_literal",
        },
    )
    keyword: Optional[List[Union[str, LiteralField]]] = Field(
        default=None,
        description="A keyword or tag describing the table.",
        json_schema_extra={
            "rdf_term": DCAT.keyword,
            "rdf_type": "rdfs_literal",
        },
    )
    column: List[Union[AnyHttpUrl, HRIColumn]] = Field(
        description="A variable (column) defines metadata about one field in the CSV file.",
        json_schema_extra={
            "rdf_term": CSVW.column,
            "rdf_type": "uri",
        },
    )


if __name__ == "__main__":
    json_models_folder = Path(Path(__file__).parents[2].resolve(), "models", "hri_dcat")
    HRITable.save_schema_to_file(path=Path(json_models_folder, "HRITable.json"), file_format="json")
    HRITable.save_schema_to_file(path=Path(json_models_folder, "HRITable.yaml"), file_format="yaml")
