# Результаты проверок

## black

Команда `black --workers 1 --check --diff src tests tools/check.py vulture_whitelist.py`.

Код возврата 0.

```text
All done! ✨ 🍰 ✨
19 files would be left unchanged.

```

## flake8

Команда `flake8 src -j 1 --extend-ignore=CCR001`.

Код возврата 0.

```text

```

## cognitive complexity

Команда `flake8 src -j 1 --select=CCR001 --max-cognitive-complexity=7`.

Код возврата 0.

```text

```

## pyrefly

Команда `pyrefly check`.

Код возврата 0.

```text
 INFO Checking project configured at `C:\Danver\Study\OKIT\dz6\pyrefly.toml`
 INFO 0 errors

```

## vulture

Команда `vulture src vulture_whitelist.py`.

Код возврата 0.

```text

```

## bandit

Команда `bandit -r src`.

Код возврата 0.

```text
Run started:2026-12-10 13:39:32.160961+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 629
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16

```

## pytest

Команда `pytest -q`.

Код возврата 0.

```text
........................................................................ [ 75%]
.......................                                                  [100%]
95 passed in 1.84s

```

