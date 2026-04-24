# HBLAB SRS Forge

BMad custom module for generating, validating, and maintaining SRS documents (D-01→D-32) following Japanese enterprise documentation standards.

## Requirements

- [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD) v6.3.0+
- BMM (BMad Method Module) installed
- Optional: PlantUML CLI (for D-05), Mermaid CLI (for D-06, D-10)

## Installation

```bash
npx bmad-method install --modules bmm,tea --custom-source https://github.com/hanhnt2-hblab/bmad-srs-document.git
```

Select "HBLAB SRS Forge" when prompted.

## Skills Included

| Code | Skill | Agent | Description |
| --- | --- | --- | --- |
| D02 | srs-d02-requirements | Mary (Analyst) | Create D-02 Requirements Specification (要件定義書) |
| D10 | srs-d10-system-architecture | Winston (Architect) | Create D-10 System Architecture (システム構成図) |
| D15 | srs-d15-external-interface | Winston (Architect) | Create D-15 External Interface Design (外部・連携IF設計書) |
| D19 | srs-d19-entity-list | Winston (Architect) | Create D-19 Entity List (エンティティ一覧) |
| D20 | srs-d20-table-definition | Winston (Architect) | Create D-20 Table Definition (テーブル定義書) |

Each skill supports **Create**, **Validate**, **Edit**, and **Resume** modes.

## Usage

After installation, invoke skills by name or trigger phrase:

- `D-02` or `create SRS` — Create requirements specification
- `D-10` or `create system architecture` — Create architecture diagrams
- `validate D-20` — Validate existing table definitions

## Configuration

During installation, you'll be asked:

| Variable | Default | Description |
| --- | --- | --- |
| `srs_artifacts` | `_bmad-output/srs-artifacts` | Output path for SRS documents |
| `srs_filename_language` | `ja` | Filename language (ja/en) |
| `srs_bilingual` | `true` | Generate bilingual docs |
| `srs_project_mode` | `greenfield` | greenfield/brownfield/feature |
| `srs_source_docs` | `source` | Path to existing source docs |

## License

UNLICENSED — Internal use only.
