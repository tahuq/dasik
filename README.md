# dasik

A tiny Python checker: kid lookup for JSON Web Tokens, readable in one sitting.

Kid lookup checks for JSON Web Tokens (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)
- [Releases](https://github.com/tahuq/dasik/releases)
- [Wiki](https://github.com/tahuq/dasik/wiki)

## Setup

```sh
pip install git+https://github.com/tahuq/dasik
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m dasik sample.jwt
```

From code:

```python
from main import run

code = run(["--json", "sample.jwt"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--no-output` | only the exit status matters |
| `--first N` | check only the first N tokens |
| `--from-stdin` | take input on standard input |
| `--apply` | write fixes to a new file |
| `--stop` | halt after the first failing check |

## The problem

What goes wrong in practice: clock skew between issuer and verifier needs a small leeway; and separately, alg none must be rejected, or anyone can forge a token.

## Checks

- The payload is only encoded, not encrypted, unless it is a JWE.
- Exp, nbf and iat are seconds since the epoch, not milliseconds.
- HS256 and RS256 confusion lets a public key be used as an HMAC secret.

## Common questions

**Large inputs?**
It reads tokens incrementally, so memory use stays low.

**Why not a full framework?**
This is meant to be dropped into a script without adding a dependency tree.


## Reporting issues

Please paste the exact input; most bugs are edge cases.

## Reference

Clock skew between issuer and verifier needs a small leeway. Alg none must be rejected, or anyone can forge a token. The payload is only encoded, not encrypted, unless it is a JWE. Exp, nbf and iat are seconds since the epoch, not milliseconds. HS256 and RS256 confusion lets a public key be used as an HMAC secret. Base64url drops padding, so standard base64 decoders may fail.

## Example run

```
[OK] dasik token=1 clock skew between issuer and verifier needs a small leeway
[FIXABLE] dasik token=2 alg none must be rejected, or anyone can forge a token
[FIXABLE] dasik token=3 the payload is only encoded, not encrypted, unless it is a J
[FIXABLE] dasik token=4 exp, nbf and iat are seconds since the epoch, not millisecon
[OK] dasik token=5 HS256 and RS256 confusion lets a public key be used as an HM
[FIXABLE] dasik token=6 base64url drops padding, so standard base64 decoders may fai
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Fails closed; options open it up. Stable ordering of results. Unclear input is flagged rather than interpreted.

## Releases

- 0.1.0 published as a GitHub release.
