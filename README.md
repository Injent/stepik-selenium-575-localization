# Stepik Selenium localization exercise

Requirements: Python 3, Chrome, Selenium, pytest.

```sh
python -m pip install selenium pytest
pytest --language=es test_items.py
pytest --language=fr -s test_items.py
```

The fixture passes the requested language to Chrome, and the test checks a unique visible add-to-basket button. Remove the `--headless=new` option in `conftest.py` for visual inspection.
