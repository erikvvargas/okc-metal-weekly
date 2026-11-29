# OKC Metal Weekly

An automated data processing and content generation pipeline for the Oklahoma City heavy music scene.

OKC Metal Weekly transforms concert schedules and music release data into publication-ready Instagram carousels for OKC Heavy Hardcore. The project combines data ingestion, transformation, configurable visual rendering, automated testing, and cloud-based execution.

**Current version:** v0.6.0

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Version](https://img.shields.io/badge/version-0.6.0-orange)
![Data Source](https://img.shields.io/badge/data-Google%20Sheets-green)
![Rendering](https://img.shields.io/badge/rendering-Playwright-blue)

## Features

### Weekly Editions

- Upcoming local heavy music shows.
- Full band lineups, venues, and optional event notations.
- New albums, EPs, and singles.
- Configurable publication date windows.
- Automatic pagination for dense show and release listings.
- Render-aware show pagination using Chromium.

### Monthly Editions

- Full calendar-month concert previews.
- Calendar cover with highlighted show dates.
- Total show, venue, and active show-day statistics.
- Monday–Sunday calendar week grouping.
- Automatic exclusion of weeks without scheduled shows.
- Full lineups and continuation slides for dense weeks.
- Automatic next-month selection or explicit month selection.
- Dedicated monthly output directories.

### Visual Rendering

- Instagram-ready 1080 × 1350 PNG images.
- Configurable color palettes.
- Custom typography and fallback fonts.
- Oklahoma City skyline backgrounds.
- Film grain, static textures, and vignette effects.
- Distressed flyer-inspired styling.

### Engineering

- Google Sheets and local CSV data sources.
- Reusable Python data transformations.
- Jinja2 HTML templating.
- Playwright and Chromium rendering.
- Automated pytest regression tests.
- GitHub Actions continuous integration.
- On-demand cloud generation.
- PowerShell execution wrappers.

## Architecture

```text
Google Sheets / Local CSV
           |
           v
     Data Ingestion
           |
           v
  Pandas Transformations
           |
     +-----+-----+
     |           |
   Weekly      Monthly
     |           |
     +-----+-----+
           |
           v
  Layout and Pagination
           |
           v
    Jinja2 Templates
           |
           v
 Playwright / Chromium
           |
           v
  Instagram PNG Images
```

The pipeline separates data ingestion, date filtering, content preparation, layout decisions, and rendering.

Google Sheets currently serves as the operational data source. A future release will introduce PostgreSQL as the persistent data layer.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline orchestration and business logic |
| Pandas | Data filtering, aggregation, and transformation |
| Google Sheets | Operational data source |
| CSV | Local data source |
| Jinja2 | HTML template rendering |
| Playwright | Browser automation and layout measurement |
| Chromium | PNG image generation |
| YAML | Project configuration |
| pytest | Automated regression testing |
| GitHub Actions | Continuous integration and cloud execution |
| PowerShell | Local execution wrappers |

## Getting Started

### Prerequisites

- Python 3.12 recommended
- Git
- Google Cloud service account for Google Sheets access
- PowerShell for optional Windows execution wrappers

### Installation

Clone the repository:

```bash
git clone https://github.com/erikvvargas/okc-metal-weekly.git
cd okc-metal-weekly
```

Create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

### Google Sheets Authentication

1. Create or select a Google Cloud project.
2. Enable the Google Sheets API and any additional APIs required by the spreadsheet client.
3. Create a service account.
4. Share the source spreadsheet with the service account email address.
5. Create and securely store a JSON service account key.
6. Place the credentials file in the project directory as `service-account.json`.

Never commit service account credentials to version control.

The Google Sheet ID is located between `/d/` and `/edit` in the spreadsheet URL.

Configure the PowerShell wrappers with the appropriate Sheet ID and credentials path.

## Usage

### Weekly Generation

Generate the automatically selected weekly edition:

```powershell
.\generate-week.ps1
```

Generate a specific weekly edition:

```powershell
.\generate-week.ps1 -Week 2026-11-27
```

Alternatively, invoke the Python generator directly:

```bash
python generate.py --mode weekly --week 2026-11-27 --sheet-id YOUR_SHEET_ID --credentials service-account.json
```

Weekly mode remains the default when `--mode` is omitted.

The automatic weekly publication window is controlled by `config.yaml`.

### Monthly Generation

Generate the next calendar month:

```powershell
.\generate-month.ps1
```

Generate a specific calendar month:

```powershell
.\generate-month.ps1 -Month 2026-12
```

Alternatively:

```bash
python generate.py --mode monthly --month 2026-12 --sheet-id YOUR_SHEET_ID --credentials service-account.json
```

Monthly editions include a calendar cover, show listings grouped by calendar week, and a closing support slide.

### Command-Line Arguments

| Argument | Description |
|---|---|
| `--mode` | `weekly` or `monthly`; defaults to weekly |
| `--week` | Explicit weekly start date in YYYY-MM-DD format |
| `--month` | Explicit monthly edition in YYYY-MM format |
| `--sheet-id` | Google Sheets spreadsheet identifier |
| `--credentials` | Path to service account JSON credentials |

The `--week` argument is only valid in weekly mode. The `--month` argument requires monthly mode.

When neither Google Sheets argument is supplied, the generator uses its local CSV data source.

## Data Sources

### Shows

| Column | Description |
|---|---|
| `date` | Show date |
| `venue` | Concert venue |
| `bands` | Pipe-separated band lineup |
| `include` | Whether the event should be published |
| `Notations` | Optional event or promoter callout |

Example:

```csv
date,venue,bands,include,Notations
2026-12-04,89th Street,Band A|Band B,TRUE,
2026-12-05,Blue Note,Band C|Band D,TRUE,TONIGHT!
```

### Releases

| Column | Description |
|---|---|
| `release_date` | Music release date |
| `artist` | Artist or band name |
| `title` | Release title |
| `type` | Album, EP, or Single |
| `include` | Whether the release should be published |

## Configuration

Project configuration is maintained in `config.yaml`.

Available settings include:

- Weekly start day and publication window.
- Image dimensions.
- Color palettes.
- Custom fonts.
- Background images.
- Grain, static, and vignette effects.
- Decorative rotations.
- Minimum and maximum font sizes.

### Color Palettes

Available built-in palettes:

- `hazard_orange`
- `blood_red`
- `electric_blue`
- `ultraviolet`

Select a palette:

```yaml
theme:
  active: "hazard_orange"
```

### Custom Fonts

Place appropriately licensed font files in:

```text
static/fonts/
```

Configure them in `config.yaml`:

```yaml
typography:
  display_file: "Hellshunx.ttf"
  condensed_file: ""
  body_file: ""
```

Fallback fonts are used when configured font files are unavailable.

### Background Images

Place background images in:

```text
static/images/
```

Configure the image filename and visual treatment:

```yaml
images:
  okc_background: "okc_skyline.jpg"
  okc_background_opacity: 0.3
```

## Output

Generated HTML and PNG files are stored in the `output/` directory.

```text
output/
├── YYYY-MM-DD_to_YYYY-MM-DD/
│   ├── 01.html
│   ├── 01.png
│   └── ...
└── monthly/
    └── YYYY-MM/
        ├── 01.html
        ├── 01.png
        └── ...
```

PNG files are intended for Instagram carousel publication. HTML files are retained for layout inspection and debugging.

## GitHub Actions

The **Generate OKC Metal Editions** workflow supports on-demand generation without requiring a local Python environment.

1. Open the repository's Actions tab.
2. Select Generate OKC Metal Editions.
3. Click Run workflow.
4. Select the appropriate branch and edition type.
5. Optionally provide a weekly start date or month.
6. Download the generated artifact after the workflow completes.

Leaving the applicable date field empty enables automatic date selection.

Required repository secrets:

- `GOOGLE_SERVICE_ACCOUNT`
- `GOOGLE_SHEET_ID`

Generation is currently manually triggered.

The separate testing workflow runs automated regression tests on repository changes.

## Testing

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run the test suite:

```bash
python -m pytest tests/ -v
```

Test coverage includes:

- Boolean inclusion flags.
- Date filtering.
- Show lineup preparation.
- Release preparation.
- Release pagination.
- Monthly date resolution.
- Leap years and year boundaries.
- Calendar week grouping.
- Monthly show statistics.
- Calendar generation.
- Empty monthly editions.
- Consistency between monthly statistics and weekly listings.

## Project Structure

```text
okc-metal-weekly/
├── .github/
│   └── workflows/
├── docs/
│   ├── architecture/
│   └── decisions/
├── static/
│   ├── fonts/
│   └── images/
├── templates/
│   └── slide.html
├── tests/
│   ├── test_transformations.py
│   └── test_monthly.py
├── config.yaml
├── generate.py
├── generate-week.ps1
├── generate-month.ps1
├── requirements.txt
├── requirements-dev.txt
├── CHANGELOG.md
└── README.md
```

## Development Roadmap

| Version | Milestone | Status |
|---|---|---|
| v0.4.0 | Visual rendering improvements | Released |
| v0.5.0 | Engineering foundation, documentation, and testing | Released |
| v0.6.0 | Monthly editions and cloud generation | Current |
| v0.7.0 | PostgreSQL integration and historical data migration | Planned |
| v0.8.0 | Repeatable ingestion, validation, and deduplication | Planned |
| v0.9.0 | dbt transformations, data quality, lineage, and analytics | Planned |
| v1.0.0 | Stable, reproducible end-to-end data pipeline | Planned |

Future development will focus on evolving the project from a content generation tool into a maintainable data engineering platform while preserving its operational usefulness.

## Documentation

- [Changelog](CHANGELOG.md)
- [Historical architecture](docs/architecture/v0.4-google-sheets.md)
- [ADR-0001: Google Sheets](docs/decisions/0001-use-google-sheets.md)

## Project Purpose

OKC Metal Weekly supports the Oklahoma City heavy music community by making local shows and new music easier to discover.

The project also serves as a practical environment for developing and applying software engineering, data engineering, automation, and data quality practices to a real-world operational workflow.

**Support local. Show up. Keep it heavy.**  