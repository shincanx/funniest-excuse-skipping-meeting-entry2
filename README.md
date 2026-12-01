# The Funniest Excuse for Skipping a Meeting — Entry 2

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

Entry 2 for the [make.fun bounty "The Funniest Excuse for Skipping a Meeting"](https://make.fun/c/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334) ($2).

## The line

> Sorry, my smart lock has decided I don't live here anymore, and it's winning the argument.

## How it works

`main.py` writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). It asserts the entry is one line of 1–140
UTF-8 characters, as the bounty gate requires, and is fully deterministic.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
