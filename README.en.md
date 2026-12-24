# Parts agent: from customer request to CAD model

[Deutsch](README.md) | **English**

A customer describes a spare part in plain text. The program reads the dimensions, checks the part
and builds a CAD model as a STEP file. When there is a risk, a person takes over.

![Parts agent in the browser](screenshot.en.png)

## Run it yourself

You need [Python 3.12](https://www.python.org/downloads/).

1. Click **Code > Download ZIP** at the top and extract the file.
2. Windows: double-click `start.bat`. Mac or Linux: run `bash start.command` in the folder.
3. The first start installs everything and takes a few minutes. Your browser then opens.
   If it doesn't, go to http://localhost:8501/?lang=en
4. Choose **English** at the top of the page.

You don't need an API key. Without one, the program reads the text with fixed rules.

## Two-minute demo

| Step | Pick a request and press "Create model" | What happens |
|---|---|---|
| 1 | M8 screws | Model, strength check and STEP file |
| 2 | Like the old one | The length is missing, so the customer has to be asked |
| 3 | Hoist | Safety-critical, so an engineer takes over |
| 4 | Two plates | Stopped, because assemblies are locked |
| 5 | Tick "Allow assemblies" on the left | The joint is built and the bolt length calculated |

You can edit the text, for example: `10 socket head screws M6 x 30 in 8.8`

## How it works

Text → `lesen.py` (read dimensions) → `teile.py` (check and build) → STEP file

The AI only reads the dimensions. Fixed code builds the model, so the same input always gives the
same part. All visible texts are in `sprache.py`. Names in the code are German.

**AI mode (optional):** set the environment variable `ANTHROPIC_API_KEY` and switch on
"Read with AI". Never write the key in the code or upload it.

**Tests:** `.venv\Scripts\python -m pytest` (Windows) or `.venv/bin/python -m pytest`

## Limits

- Prototype with invented customers, built with Claude
- Threads are not modelled
- The strength check is only a static estimate for tension
- No direct connection to Siemens NX or an ERP system yet
