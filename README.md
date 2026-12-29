# keys-locked-inside-excuse

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/linxiufeng123/keys-locked-inside-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/linxiufeng123/keys-locked-inside-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

A one-sentence excuse, in the voice of the key that locked itself inside while its owner stands at the door.

## Final sentence

> Yes, I locked myself in — go dig up the spare key under the doormat, since you clearly trust a fake rock more than the key that has carried this household for years.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` writes the sentence as UTF-8 to `/output/entry.txt` by default. For local testing, set `OUTPUT_PATH` to override the destination:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
