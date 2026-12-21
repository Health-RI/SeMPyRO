# Changelog

All notable changes to this project will be documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).


## [v2.3.0] - 2026-12-21

### Added
- feat: update SeMPyRO to Health-RI metadata model v2.1.0 (#149) by @Alexander Harms in 8f0a6b0


### Changed
- build(deps): bump SonarSource/sonarqube-scan-action from 8 to 9 (#155) by @dependabot[bot] in 433aa51
- build(deps): bump actions/setup-python from 6 to 7 (#150) by @dependabot[bot] in 9caf5e4
- build(deps): bump pypa/gh-action-pypi-publish from 1.14.0 to 1.14.3 by @dependabot[bot] in e901f06
- build(deps): bump pydantic from 2.13.4 to 2.13.5 by @dependabot[bot] in 955526a
- docs: add CITATION.cff and validation workflow (#141) by @kburger in f56cca4
- build(deps): update pydantic requirement from ~=2.13.0 to >=2.13,<2.15 by @dependabot[bot] in 7be6139
- Add uv package ecosystem to Dependabot config by @Quinten in c426f06
- build(deps): bump actions/setup-python from 6 to 7 by @dependabot[bot] in bae1c7a
- Change sempyro classes to inherit from DCAT by @Quinten in 4b7e047
- test: add regression test for constructing models with None via kwargs by @kburger in 7ecbd58
- chore: regenerate model schema snapshots for Optional[] fields by @kburger in 8aef231
- release: bump version to 2.2.0 by @kburger in e77f10f
- test: add regression test for constructing models with None via kwargs by @kburger in 815bd75
- chore: regenerate model schema snapshots for Optional[] fields by @kburger in 8c0ea92
- build(deps): bump actions/checkout from 6 to 7 by @dependabot[bot] in 0740f6e
- build(deps): bump SonarSource/sonarqube-scan-action from 7 to 8 by @dependabot[bot] in f520261
- Create uv.lock by @Quinten in 0e5a2a3
- Update pyproject.toml by @Quinten in 20e40ac
- Bump pydantic, update test matrix and schema by @Quinten in 149ec91
- build(deps): bump pypa/gh-action-pypi-publish from 1.13.0 to 1.14.0 by @dependabot[bot] in b301422


### Fixed
- fix: updated uv.lock by @Alexander Harms in ab9c0eb
- Added pytest to dev dependency and fix test by @Quinten in fb754c8
- fix: reserializes models with pydantic 2.13 by @Alexander Harms in 49deb59
- fix: reserializes models by @Alexander Harms in 5265896
- fix: reserializes the model files by @Alexander Harms in caa5caa
- fix: make optional HEALTHDCATAP fields accept None by @Alexander Harms in 61a0514
- fix: change rendered model files by @Alexander Harms in 719ce2f
- fix: add updated model files by @Alexander Harms in df3b98c
- fix: typo in HRICatalog by @Alexander Harms in 9f80834
- fix: wrap non-required fields in Optional[] to accept explicit None by @kburger in f9e3cc8
- fix: wrap non-required fields in Optional[] to accept explicit None by @kburger in 8f7c534


##  [v2.3.0] - Unreleased

### Added
- feat(hri_dcat): add `HRIColumn`, `HRITable`, `HRITableGroup` and `HRIProvenanceStatement` classes (Health-RI v2.1.0)
- feat(namespaces): add `EDAM`, `HRI` and `SCHEMA` namespaces and `HEALTHDCATAP.hasVariables`
- feat(hri_dcat): add `HRIActivity` and `HRIDistribution.availability`

### Changed
- feat(hri_dcat): sync property descriptions with Health-RI v2.1.0
- test(hri_dcat): check new classes against Health-RI v2.1.0 known good data
- feat(hri_dcat): cardinality relaxed from required to optional (0..n) for `HRIDistribution` `format`, `rights` and `byte_size`, `HRIDatasetSeries.contact_point` and `HRIVCard.formatted_name` (Health-RI v2.1.0); code or schemas relying on these being required will behave differently
- fix(dcat): `has_version` now emits `dcat:hasVersion` instead of `dct:hasVersion`
- fix(hri_dcat): `HRIAgent.publisher_note` and `publisher_type` now emit the lowercase `healthdcatap:publishernote` and `healthdcatap:publishertype` predicates

### Deprecated
Per Health-RI v2.1.0, to be removed or changed in the next major release:
- `HRIAgent`: `spatial`, `publisher_note`, `publisher_type`
- `HRIDataService`: `creator`
- `HRIDistribution`: `retention_period` (use `availability`)
- `HRIDataset`: `code_values` (Wikidata URIs will be replaced with free text); `coding_system`, `conforms_to`, `health_theme` (Wikidata URIs will be replaced with controlled vocabulary terms)


##  [v2.2.0] - 2026-03-06

### What's Changed
- Docs/update docs by @qplevier in https://github.com/Health-RI/SeMPyRO/pull/112
- feat(healthdcat) add Healthdcat to Sempyro by @hcvdwerf in https://github.com/Health-RI/SeMPyRO/pull/119
- build(deps): bump actions/upload-artifact from 4 to 6 by @dependabot[bot] in https://github.com/Health-RI/SeMPyRO/pull/115
- build(deps): update ruamel-yaml requirement from ~=0.18.5 to >=0.18.5,<0.20.0 by @dependabot[bot] in https://github.com/Health-RI/SeMPyRO/pull/116
- build(deps): bump actions/checkout from 4 to 6 by @dependabot[bot] in https://github.com/Health-RI/SeMPyRO/pull/111
- build(deps): bump actions/download-artifact from 5 to 7 by @dependabot[bot] in https://github.com/Health-RI/SeMPyRO/pull/114
- build(deps): bump SonarSource/sonarqube-scan-action from 6 to 7 by @dependabot[bot] in https://github.com/Health-RI/SeMPyRO/pull/113
- Added Goe example by @hcvdwerf in https://github.com/Health-RI/SeMPyRO/pull/120
- fix: wrong rdf_term for temporal_resolution by @agjharms in https://github.com/Health-RI/SeMPyRO/pull/121
- Rename optional dependency group to 'notebook-docs' by @waakanni in https://github.com/Health-RI/SeMPyRO/pull/118
- fix: remove obsolete comment by @hcvdwerf in https://github.com/Health-RI/SeMPyRO/pull/125
- build(deps): bump actions/upload-artifact from 6 to 7 by @dependabot[bot] in https://github.com/Health-RI/SeMPyRO/pull/123
- build(deps): bump actions/download-artifact from 7 to 8 by @dependabot[bot] in https://github.com/Health-RI/SeMPyRO/pull/122


## [v2.1.0] - 2025-10-02

### Added
- feature: update GDI-notebook to include AF-beacon and fix some values. by @PatrickDekkerHealthRI in cec947f


### Changed
- docs: adds prompts for username and password by @Alexander Harms in 4d42c73
- restructure test run by @Hans-christian in 2187736
- build(deps): bump email-validator from 2.2.0 to 2.3.0 by @dependabot[bot] in aa3fd1a
- build(deps): bump actions/setup-python from 5 to 6 by @dependabot[bot] in ec8de5f
- build(deps): bump pypa/gh-action-pypi-publish from 1.12.4 to 1.13.0 by @dependabot[bot] in 0c37d6e


### Fixed
- fix(ci): changes version increment method by @Alexander Harms in 5a8e990
- fix: removes commented out code by @Alexander Harms in 09d7aa9
- fix sonar cloud by @Hans-christian in 43ec448
- fix(ci): fix ci dependencies by @Alexander Harms in 6ae54e6


## [v2.0.3] - 2025-07-17

### Changed
- docs: cleans up CHANGELOG.md by @Alexander Harms in 3691cd6
- doc: update CHANGELOG.md for v2.0.2 by @Health-RI Admin in d383f75
- docs: cleans up CHANGELOG.md by @Alexander Harms in 9808bce
- doc: update CHANGELOG.md for v2.0.2 by @Health-RI Admin in ae87d1d


### Fixed
- fix(ci): publish pypi on workflow dispatch, test on PR ready to review by @Alexander Harms in 7afc64b
- fix: fixes serialized models by @Alexander Harms in 3c7c7ac
- fix: corrects description of 'other identifier' by @Alexander Harms in 31fa331
- fix: update Jupyter notebook and serialized models by @Alexander Harms in da30ea0
- fix: other identifier in HRI Dataset should be a list by @Alexander Harms in 62ca85b
- fix(ci): publish pypi on workflow dispatch, test on PR ready to review by @Alexander Harms in 601d899


## [v2.0.2] - 2025-07-07

### Changed
- ci: adds sonarqube cloud and release workflow by @Alexander Harms in ac9f249
- Update pyproject.toml by @Daniel Kapitan in 7386f8c
