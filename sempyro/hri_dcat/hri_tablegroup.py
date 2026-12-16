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

from pydantic import AnyHttpUrl, ConfigDict, Field
from rdflib.namespace import CSVW, DCTERMS

from sempyro import LiteralField, RDFModel
from sempyro.hri_dcat.hri_table import HRITable


class HRITableGroup(RDFModel):
    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": [
                "https://www.w3.org/ns/csvw",
                "https://health-ri.atlassian.net/wiki/spaces/FSD/pages/121110529/Core+Metadata+Schema+Specification",
                "https://w3id.org/health-ri/metadata/docs",
            ],
            "$namespace": str(CSVW),
            "$IRI": CSVW.TableGroup,
            "$prefix": "csvw",
        },
    )

    table: List[Union[AnyHttpUrl, HRITable]] = Field(
        description="A table is a single CSV file within a CSVW Table Group.",
        json_schema_extra={
            "rdf_term": CSVW.table,
            "rdf_type": "uri",
        },
    )
    title: List[Union[str, LiteralField]] = Field(
        description="Table group title.",
        json_schema_extra={
            "rdf_term": DCTERMS.title,
            "rdf_type": "rdfs_literal",
        },
    )


if __name__ == "__main__":
    json_models_folder = Path(Path(__file__).parents[2].resolve(), "models", "hri_dcat")
    HRITableGroup.save_schema_to_file(path=Path(json_models_folder, "HRITableGroup.json"), file_format="json")
    HRITableGroup.save_schema_to_file(path=Path(json_models_folder, "HRITableGroup.yaml"), file_format="yaml")
