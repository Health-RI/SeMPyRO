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
from rdflib.namespace import CSVW, DCTERMS

from sempyro import LiteralField, RDFModel


class HRIColumn(RDFModel):
    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": [
                "https://www.w3.org/ns/csvw",
                "https://health-ri.atlassian.net/wiki/spaces/FSD/pages/121110529/Core+Metadata+Schema+Specification",
                "https://w3id.org/health-ri/metadata/docs",
            ],
            "$namespace": str(CSVW),
            "$IRI": CSVW.Column,
            "$prefix": "csvw",
        },
    )

    name: Union[str, LiteralField] = Field(
        description="A technical name given to the Variable as it appears in the CSV file.",
        json_schema_extra={
            "rdf_term": CSVW.name,
            "rdf_type": "rdfs_literal",
        },
    )
    title: List[Union[str, LiteralField]] = Field(
        description="A human-readable name given to the Variable.",
        json_schema_extra={
            "rdf_term": CSVW.title,
            "rdf_type": "rdfs_literal",
        },
    )
    description: List[Union[str, LiteralField]] = Field(
        description="Variable description.",
        json_schema_extra={
            "rdf_term": DCTERMS.description,
            "rdf_type": "rdfs_literal",
        },
    )
    datatype: Union[str, LiteralField] = Field(
        description="Specifies the expected datatype of the values in the column.",
        json_schema_extra={
            "rdf_term": CSVW.datatype,
            "rdf_type": "rdfs_literal",
        },
    )
    property_url: Optional[AnyHttpUrl] = Field(
        default=None,
        description="A URI template used to define the RDF predicate associated with the values in the column, "
        "relative to each row.",
        json_schema_extra={
            "rdf_term": CSVW.propertyUrl,
            "rdf_type": "uri",
        },
    )


if __name__ == "__main__":
    json_models_folder = Path(Path(__file__).parents[2].resolve(), "models", "hri_dcat")
    HRIColumn.save_schema_to_file(path=Path(json_models_folder, "HRIColumn.json"), file_format="json")
    HRIColumn.save_schema_to_file(path=Path(json_models_folder, "HRIColumn.yaml"), file_format="yaml")
