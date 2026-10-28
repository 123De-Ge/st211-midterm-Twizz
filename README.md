# Twizz — Bookstore Testing Midterm

A Python testing project for **ST211 / Automated Software Testing (192-211)**. We use pytest to check an in-memory bookstore, investigate defects, audit supplied AI-generated tests, and run automated checks with GitHub Actions.

[![CI](https://github.com/123De-Ge/st211-midterm-Twizz/actions/workflows/ci.yml/badge.svg)](https://github.com/123De-Ge/st211-midterm-Twizz/actions/workflows/ci.yml)

## Group members

| Name | Student ID |
|---|---|
| Arnt Htoo Lwin | 6705142035 |
| Zaw Ye Yint Htoo | 6705142041 |
| Khin Sandar Htun | 6705142033 |
| Hnin Ei Ei Win | 6705142036 |
| Saw James Htun Hla Baw | 6705142031 |

Individual test contributions are credited in test docstrings. The Git history records changes made during the project.

## What the application does

The application consists of three Python classes:

- **Users:** registers accounts and checks login credentials.
- **Catalog:** stores products and searches their titles.
- **Cart:** adds and removes products, calculates totals, checks out orders, records order history, and imports products in bulk.

This is a small application for testing exercises. Data is held in memory; there is no web server, database, or payment integration to start.

## Setup

Install Git and Python. GitHub Actions uses **Python 3.11**; the project has also been tested locally with Python 3.13.7. Access to this private repository requires a GitHub account with permission.

Clone the group repository:

```sh
git clone https://github.com/123De-Ge/st211-midterm-Twizz.git
cd st211-midterm-Twizz
```

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, you can install dependencies and run tests directly with the environment's interpreter:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
```

### macOS / Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run all commands below from the repository root with the virtual environment activated.

## Run the project tests

Run the full project suite:

```sh
python -m pytest -v
```

Run a particular category:

| Purpose | Command |
|---|---|
| Basic feature checks | `python -m pytest -m smoke -v` |
| Checks for previously observed defects | `python -m pytest -m regression -v` |
| Tests using large datasets or many operations | `python -m pytest -m slow -v` |
| Show the longest-running tests | `python -m pytest -v --durations=10` |
| Run the bonus test only | `python -m pytest tests/test_bookstore.py::test_large_order_processing -v` |

The project suite currently contains **15 tests**: 5 smoke tests, 7 regression-only tests, 2 slow-only tests, and 1 bonus test marked both regression and slow. Therefore, selecting `regression` runs 8 tests and selecting `slow` runs 3 tests. Counts overlap because the bonus test belongs to both categories.

`pytest.ini` registers the markers, enables strict marker checking, and limits default discovery to `tests/`. An unregistered marker is treated as an error.

### What the tests demonstrate

- **Smoke tests** cover registration, login with correct and incorrect passwords, product storage, adding to a cart, and checkout with a non-empty cart. They should pass on the original supplied application and detect major feature failures.
- **Regression tests** exercise the group's recorded findings. They should fail on the original application and pass with the corresponding fixes.
- **Slow tests** exercise bulk import and search, and repeated cart operations with large datasets.
- **The bonus test** checks a large order while exercising the corrected import count and total calculation. Its regression and slow markers describe different properties of the same test.

Passing the project tests is evidence for their assertions; it does not establish that every possible defect is fixed or that the lecturer's hidden acceptance tests will pass.

## Audit the supplied AI-generated tests

The supplied audit tests are separate from the project suite:

```sh
python -m pytest ai_review/test_ai_generated.py -v
```

To run one audit test:

```sh
python -m pytest ai_review/test_ai_generated.py -k test_cart_total_sums_items -v
```

These tests are deliberately mixed in quality. In particular, `test_search_is_limited_to_ten_results` demands an unsupported ten-result limit and fails on both versions used in the audit. A failure in this separate audit set is not automatically an application defect. Do not change the application simply to satisfy an unsupported assertion.

[AI_USAGE.md](AI_USAGE.md) records the commands, actual outputs, explanations, and verdicts for all eight audit tests. Its historical evidence compares the shipped-equivalent application at `24939d8` with the relevant fixed module from `9415709`; it does not claim that those outputs were produced from the latest commit.

## Continuous integration

The [CI workflow](.github/workflows/ci.yml) uses Ubuntu and Python 3.11.

| Trigger | Jobs run |
|---|---|
| Push or pull request | Smoke tests |
| Nightly schedule | Full project suite, including slow tests |
| Manual run | Both smoke tests and the full project suite |

The nightly schedule is **19:00 UTC**, which is **02:00 the following day in Bangkok (UTC+7)**. Scheduled runs may start later than their configured time.

To run both jobs manually, open [Actions → CI](https://github.com/123De-Ge/st211-midterm-Twizz/actions/workflows/ci.yml), choose **Run workflow**, select `main`, and start the run. Check that both jobs finish successfully.

The CI badge links to workflow results. Check the Actions run for the exact submission commit; an older successful run does not verify later changes. The separate `ai_review/` audit set is excluded from the default project suite.

## Project structure

```text
.github/workflows/ci.yml      GitHub Actions workflow
bookstore_app/
    __init__.py              Package exports
    users.py                 Account registration and login
    catalog.py               Product storage and search
    cart.py                  Cart, orders, and bulk import
tests/test_bookstore.py      Smoke, regression, slow, and bonus tests
ai_review/test_ai_generated.py
                             Supplied tests for the AI audit
pytest.ini                   Test discovery and registered markers
requirements.txt             Python dependencies
REPORT.md                    Parts A/B, Part F, and bonus explanation
FINDINGS.md                  Bug investigation log (Part D2)
AI_USAGE.md                  AI declaration and test audit (Part D3)
README.md                    Setup and project guide
```

## Submission documents

| Document | Contents |
|---|---|
| [REPORT.md](REPORT.md) | Test types, scenario classifications, team reflection, and bonus rationale |
| [FINDINGS.md](FINDINGS.md) | Suspected defects, reproduction steps, observed and expected results, and fixes |
| [AI_USAGE.md](AI_USAGE.md) | Declared AI assistance, supplied-test audit, evidence, coverage, and reflection |
| [tests/test_bookstore.py](tests/test_bookstore.py) | Authored test suite |

Keep these documents consistent with the code and actual evidence. The AI declaration must describe the tools used and whether their output was accepted, modified, or rejected. A README and passing local tests do not replace the lecturer's submission requirements.
