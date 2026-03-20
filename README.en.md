# Latex CLI

## Description

This is a CLI tool that zips a local LaTeX project folder, uploads it to a compile API, saves the generated PDF in the same folder, and opens it automatically. It is designed to work together with this [API](https://github.com/fyrahundra/latex_api).

## Content

- [Installation](#installation)
- [Usage](#usage)
- [Features](#features)

## Installation

### Prerequisites

- Python 3.10+
- `pip` available in terminal
- A running latex compile API at `http://localhost:8080/compile`

### Step-by-step setup

1. Clone the repository and move into the project folder:

```bash
git clone https://github.com/fyrahundra/latex_cli.git
cd latex_cli
```

2. Install with `pip` (editable install for development):

```bash
pip install -e .
```

Optional: install directly from GitHub:

```bash
pip install git+https://github.com/fyrahundra/latex_cli.git
```

3. Verify the command is available:

```bash
latex-compile --help
```

4. Make sure the compile API is running locally:

```text
http://localhost:8080/compile
```

If your API runs on another URL, update `API_URL` in `latex_cli/cli.py`.

## Usage

1. Run the CLI with a path to your LaTeX project folder:

```bash
latex-compile /path/to/latex-project
```

2. The CLI will:

- Create `/path/to/latex-project.zip`
- Upload it to the API
- Save the compiled PDF as `/path/to/latex-project/latex-project.pdf`
- Remove the temporary zip file
- Open the PDF in your default viewer

Example:

```bash
latex-compile ./my-report
```

## Features

- Zips a full LaTeX project directory.
- Uploads project archives to a compile API.
- Saves returned PDF directly into the original project folder.
- Automatically cleans up the temporary ZIP file.
- Opens the compiled PDF in the default system viewer.