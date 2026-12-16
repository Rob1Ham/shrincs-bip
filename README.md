# SHRINCS

This repository is the staging ground for work on the SHRINCS specification document and accompanying BIPs.

> [!WARNING]
>
> All code and cryptography specified in this repository are highly experimental and subject to change.
>
> Formal security proofs and optimized implementations are forthcoming as future work.


## Development tools

Run the [Makefile](./Makefile) targets from the repository root. CI runs the tests on Python 3.13.

- `make template` needs Python 3.9 or newer for `str.removesuffix`.
- `make test` uses only the standard library. The address tests rely on the default byte order for `int.to_bytes`, available in Python 3.11 and newer.
- `make lint` runs mypy. Its [plugin](./tools/mypy_plugin.py) requires mypy itself to run under Python 3.10 or newer.

The Makefile defaults to `python3` and `mypy`. Override them independently with `PYTHON` and `MYPY`, for example `make test PYTHON=python3.13`.

## Templating

The SHRINCS specification in [`SHRINCS.md`](./SHRINCS.md) includes Python reference code and documentation defined inline at [`impl/shrincs.py`](./impl/shrincs.py). We use simple templating to pull Python code and docstrings from `shrincs.py`.

If you wish to make changes to the specification of SHRINCS functions inside of a `<!-- DOC START xyz -->` ... `<!-- DOC END xyz -->` templating envelope, please make the changes directly in `shrincs.py` first, and then run `make template`.

>[!WARNING]
> Running the templating script will overwrite `SHRINCS.md`. Make sure you have saved and committed other important changes first!

```sh
make template
```

The optional [pre-commit hook](./tools/pre-commit) checks the staged specification using `python3` from your `PATH`.
Run `git rev-parse --git-path hooks/pre-commit` from the repository root to locate the hook, including in a linked worktree.
If the path is unused and you control the hooks directory, copy `tools/pre-commit` to that path and make it executable.
If you already have a hook or use a shared `core.hooksPath`, integrate the check with your existing setup.


## BIP draft

> [!WARNING]
> `make bip-shrincs` removes the entire `bips/` directory before rebuilding it. This also applies to `make all` and plain `make`.
> Keep any files you want to preserve outside that directory.

`make bip-shrincs` regenerates the specification, then writes `bips/bip-0363.md` and its auxiliary files under `bips/bip-0363/`.
To propose the draft, copy the contents of `bips/` into the root of a checkout of the BIPS repository and open a pull request.
