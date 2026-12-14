# Changelog

All notable changes to this project will be documented in this file.

## [0.5.0] - 2026-12-14
### Added
- Shared `BaseClient` HTTP abstraction with `requests.Session` connection pooling and optional `session` injection on `OneChat` and all senders
- Explicit `__all__` exports in `one_chat` for clean wildcard imports
- `[project.optional-dependencies]` (`dev`) in `pyproject.toml`
- Python 3.13 support in classifiers and CI matrix
- Expanded `SECURITY.md` and clear unofficial library disclaimer across `README.md`, `pyproject.toml`, and `SECURITY.md`

### Changed
- Consolidated packaging configuration into `pyproject.toml` with dynamic versioning (`one_chat.__version__`) and removed redundant `setup.py`
- Dropped EOL Python 3.8 and 3.9; now requires Python >= 3.10
- Global wrapper functions now raise `RuntimeError` instead of bare `Exception` when uninitialized
- Complete return type annotations across `one_chat/__init__.py`, `one_chat/one_chat.py`, and all senders

### Fixed
- `README.md` quickstart/example `init()` parameter name (`authorization_token` instead of `authorization`) and Build Status badge (`test.yml`)
- `send_file()` now catches `OSError` when opening files and sends `os.path.basename(file_path)` as the multipart filename
- `send_location()` now accepts `float` or `str` coordinates and omits `custom_notification` when `None`
- Safe JSON parsing for HTTP 200 responses with non-JSON bodies
- `FriendAndGroupManager.list_friend_ids()` and `list_group_ids()` safely skip items missing ID keys

## [0.4.2] - 2025-09-19
### Changed
- Added comprehensive docstrings/comments across all classes and functions in `one_chat` package
- No functional changes; public API remains the same

## [0.4.1] - 2025-09-15
### Added
- Extensive unit tests across all senders and wrappers
- Issue/PR templates, CONTRIBUTING.md, SECURITY.md
- .env.example for safe local usage

### Changed
- Python support: requires Python >= 3.8 (classifiers updated)
- Typing compatibility for 3.8 (avoid built-in generics like list[str])
- Standardized error handling (fail status) in broadcast sender
- Requests dependency relaxed to `>=2.32.2` for Py3.8 CI
- Consistent request timeouts across all HTTP calls
- CI workflow for lint/type/test on PR and push

### Fixed
- Broadcast API normalization and type handling for recipients
- Mypy clean across the codebase

## [0.4.0] - 2025-09-15
### Added
- CI workflow for lint, type check, tests
- CONTRIBUTING.md, SECURITY.md, issue/PR templates
- pyproject.toml configuration; typed marker `py.typed`
- Examples folder
- Basic unit tests for message and broadcast

### Changed
- Broadcast API now accepts lists consistently; normalizes single string
- Added request timeouts across all network calls
- Consistent error handling for senders
- Relax dependency: `requests>=2.32.2` to support Python 3.8 CI
