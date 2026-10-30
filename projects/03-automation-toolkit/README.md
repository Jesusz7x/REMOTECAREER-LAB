# Automation Toolkit

The single implementation is [`tools/automation_toolkit.py`](../../tools/automation_toolkit.py); this project entry documents the portfolio project without duplicating source code.

## Requirements and run

Python 3.10+; Python standard library only. From repository root:

```sh
python3 tools/automation_toolkit.py --help
python3 tools/automation_toolkit.py organize /path/to/a/test-copy --mode extension
```

Review the preview before adding `--apply`. The command asks for confirmation; `--yes` explicitly skips that prompt. See [tool documentation](../../tools/README.md) for duplicate scans, batch rename, reports, folder validation, and safe CSV/JSON conversion.

## Tests

`python3 -m unittest discover -s tests -p test_automation_toolkit.py -v` (or run the complete suite with `python3 scripts/run_checks.py`).

## Security and limits

The program never deletes files. Move plans refuse already occupied destinations during preflight; if the operating system reports an error after a multi-file plan has begun, earlier moves are not automatically rolled back. It processes only top-level files for organization and renaming. Test against a disposable folder first. No XLSX/PDF conversions are claimed.

## License

MIT; see repository `LICENSE`.
