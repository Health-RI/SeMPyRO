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
from typing import List

from pydantic import AnyHttpUrl, ConfigDict, Field
from rdflib import PROV, DCTERMS

from sempyro.prov import Activity


class HRIActivity(Activity):
    """
    The vCard class is equivalent to the new Kind class, which is the parent for the four explicit types
    of vCards (Individual, Organization, Location, Group)
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": [
                "https://www.w3.org/TR/prov-o/",
                "https://health-ri.atlassian.net/wiki/spaces/FSD/pages/121110529/Core+Metadata+Schema+Specification",
                "https://w3id.org/health-ri/metadata/docs",
            ],
            "$namespace": str(PROV),
            "$IRI": PROV.Activity,
            "$prefix": "prov"
        },
    )

    type: List[AnyHttpUrl] = Field(
        description="The nature or genre of the resource.",
        json_schema_extra={
            "rdf_term": DCTERMS.type,
            "rdf_type": "uri",
        },
    )


if __name__ == "__main__":
    json_models_folder = Path(Path(__file__).parents[2].resolve(), "models", "hri_dcat")
    HRIActivity.save_schema_to_file(path=Path(json_models_folder, "HRIActivity.json"), file_format="json")
    HRIActivity.save_schema_to_file(path=Path(json_models_folder, "HRIActivity.yaml"), file_format="yaml")
