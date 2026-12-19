# REST API Test Automation with Python and pytest

![API tests](https://github.com/Bradley2507/api-testing-pytest/actions/workflows/api-tests.yml/badge.svg)

Automated tests for a public REST API ([JSONPlaceholder](https://jsonplaceholder.typicode.com)),
written in Python with **pytest** and **requests**. The tests run automatically with
**GitHub Actions** on every push, on every pull request and once a day.

## What is tested

| Area | Examples |
|------|----------|
| Status codes | `200`, `201`, `404` for each endpoint |
| CRUD | create (`POST`), read (`GET`), update (`PUT`, `PATCH`), delete (`DELETE`) |
| Response schema | every post, comment and user is validated with **JSON Schema** |
| Filters and nested routes | `/posts?userId=1`, `/posts/1/comments` give consistent results |
| Data integrity | unique IDs and emails, no post linked to an unknown user |
| Negative cases | unknown IDs, unknown routes, empty filter results |
| Performance | basic response time check |

25 test cases in total, grouped with pytest markers: `smoke`, `crud`, `negative`.

## Tech stack

- Python 3.11+
- [pytest](https://docs.pytest.org/) (fixtures, parametrization, markers)
- [requests](https://requests.readthedocs.io/) (HTTP session with timeout and retries)
- [jsonschema](https://python-jsonschema.readthedocs.io/) (response validation)
- [pytest-html](https://pytest-html.readthedocs.io/) (HTML test report)
- GitHub Actions (CI on Python 3.11, 3.12 and 3.13)

## Project structure

```
api-testing-pytest/
├── api_client/
│   └── client.py          # reusable HTTP client (base URL, timeout, retries)
├── tests/
│   ├── conftest.py        # shared fixtures
│   ├── schemas.py         # JSON Schemas of the API responses
│   ├── test_posts.py
│   ├── test_comments.py
│   └── test_users.py
├── .github/workflows/
│   └── api-tests.yml      # CI pipeline
├── pytest.ini
└── requirements.txt
```

## Run the tests locally

```bash
git clone https://github.com/Bradley2507/api-testing-pytest.git
cd api-testing-pytest
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

pytest                           # all tests
pytest -m smoke                  # only the smoke tests
pytest --html=reports/report.html --self-contained-html   # with an HTML report
```

The API address can be changed without touching the code, for example to test a staging environment:

```bash
API_BASE_URL=https://staging.example.com pytest
```

## Continuous integration

The workflow [`.github/workflows/api-tests.yml`](.github/workflows/api-tests.yml) installs the
dependencies, runs the whole suite on three Python versions and uploads the HTML and JUnit
reports as build artifacts (tab **Actions** → a run → **Artifacts**).

## Possible next steps

- Test an API with authentication (token) and a real database behind it
- Generate test data with Faker
- Add an Allure report
- Run the tests in a Docker container
