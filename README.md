# ibm-watson-quotes

Famous quotes from Thomas Watson and other IBMers. Built as a simple package for
practicing publishing to PyPI.

> **Note:** This module exists only to test the PyPI publishing process. It is
> not intended or expected for production use.

> Attributions are the commonly cited ones; some are of uncertain provenance.

## Usage

```python
from watson_quotes import all_quotes, by_author, random_quote

print(random_quote())
for q in by_author("Watson"):
    print(q)
```

```console
$ watson-quotes              # all quotes
$ watson-quotes --random     # one random quote
$ watson-quotes -a Gerstner  # filter by author
$ python -m watson_quotes
```

## Development and publishing

```console
$ uv venv && source .venv/bin/activate
$ uv pip install -e . pytest build twine
$ pytest
$ python -m build
$ twine check dist/*
$ twine upload --repository testpypi dist/*   # practice run on TestPyPI
$ twine upload dist/*                         # real PyPI
```

The distribution is named `ibm-watson-quotes` (install with
`pip install ibm-watson-quotes`; import as `watson_quotes`). PyPI has no
namespaces, so publishing under the IBM organization means the project must be
created in (or transferred to) the IBM organization on PyPI, and the uploading
account or token must have rights there. Bump `__version__` in
`src/watson_quotes/__init__.py` for each upload, since PyPI does not allow
re-uploading a version.
