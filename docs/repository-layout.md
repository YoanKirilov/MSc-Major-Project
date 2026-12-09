# Repository map

[Project home](../README.md) · [Documentation](README.md)

The public repository contains the application, runnable tests, repeatable scripts
and maintained documentation. Generated dissertation bundles and real report stores
have a separate local role.

## Public source layout

```text
MSc-Major-Project/
├── app/                     Application and browser interface
├── tests/                   Runnable Python, JavaScript and browser checks
├── scripts/                 Verification, packaging and evaluation tools
├── docs/
│   ├── README.md            Documentation routes by task
│   ├── getting-started.md   Installation, desktop startup and configuration
│   ├── launcher-help.html   Local browser-readable startup help
│   ├── assets/              GitHub documentation artwork
│   ├── evaluation/templates/ Empty forms and lab expectations
│   ├── reference/           Dated reference assets
│   └── archive/
│       ├── records/         Dated plans and verification records
│       └── snapshots/       Superseded guide versions
├── deployment/             Deferred optional Pi-hole material
├── .github/                CI workflow and contribution guidance
├── .vscode/tasks.json      Supplied backend task
├── Start NetGuard.cmd      Windows project-folder launcher after setup
├── pyproject.toml          Package, GUI entry point, tool and test configuration
├── requirements*.lock      Pinned dependency environments
└── .env.example            Configuration example, not automatically loaded
```

## Choose the right place

| Material | Location |
| --- | --- |
| Runtime features | [`app/`](../app/README.md) |
| Runnable regressions and safe fixtures | [`tests/`](../tests/README.md) |
| Repeatable project commands | [`scripts/`](../scripts/README.md) |
| Operating and reference guides | [Documentation index](README.md) |
| Empty evaluation forms | [`evaluation/templates/`](evaluation/templates/README.md) |
| Dated plans and test narratives | [Archive records](archive/README.md) |
| CI configuration | [GitHub workflow guide](../.github/README.md) |

## Dependency files stay at the root

`requirements.lock` pins the application environment. The development, security,
build and test-client lock files have distinct documented jobs. Installation, CI
and package checks use their established root paths beside `pyproject.toml`.

## Local generated material

The author's workspace also contains `testing/`, `others/` and
`GENERATED-CONTENT.html`. They organise generated testing evidence, design/implementation
material and local navigation. They are excluded from Git, along with environments,
caches and `.test-artifacts/`. They are not additional application packages.

Keep the configured report store separate from public source. A local `data/` store
is also ignored when `APP_DATA_DIR` is explicitly set there. Selected examples need
their own source labels and privacy review before addition to public documentation.

## Path changes on 8 December 2026

| Previous location | Organised location |
| --- | --- |
| Four evaluation templates directly under `docs/` | [`docs/evaluation/templates/`](evaluation/templates/README.md) |
| `docs/literature-alignment-implementation-20261029.md` | [Dated archive record](archive/records/literature-alignment-implementation-20261029.md) |

Relative links and the template-loading regression follow these paths. Source,
test-suite, script and dependency entry points retain their established locations.
