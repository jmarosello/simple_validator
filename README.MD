# Simple Validator

A config file validator that loads JSON, checks its contents against a set of
rules, and reports failures through a custom exception hierarchy.

## How to run

The script runs through six test files and prints the outcome for each.

## Test files

Each file targets one specific failure path:

| File | Problem | Expected result |
|---|---|---|
| `config.json` | none — valid config | `OK` with the loaded data |
| `missing.json` | file does not exist | `ConfigFileError` |
| `broken.json` | malformed JSON, missing a closing brace | `ConfigFileError` |
| `bad_host.json` | `host` is an empty string | `ConfigValidationError` |
| `bad_port.json` | `port` is 99999, outside the valid range | `ConfigValidationError` |
| `missing_key.json` | `debug` key is absent | `ConfigValidationError` |

## Exception hierarchy

Catching `ConfigError` handles both. Catching a child handles just that kind.

## What I learned

- `raise` aborts a function immediately — it does not return a value
- `finally` runs before the exception reaches the caller, and also runs on
  successful returns
- `except` blocks are checked top to bottom, so a broad handler placed above a
  narrow one makes the narrow one unreachable
- Custom exception classes let the caller distinguish a file problem from a
  data problem without knowing anything about JSON parsing or port ranges

## Still to do

- Validate several config files and collect all errors instead of stopping at
  the first
- Support optional keys with default values