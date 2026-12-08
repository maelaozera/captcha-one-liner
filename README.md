# Funniest CAPTCHA One-Liner

[![Competition](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/maelaozera/captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/maelaozera/captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
bounty on make.fun: a program that writes the single funniest line a CAPTCHA
challenge could say to a human proving they are not a robot.

The CAPTCHA has been watching how fast the human clicked, and it turns that
observation into a polite, suspicious, faintly smug accusation with a sting
aimed squarely at the human.

## Run

```sh
python3 main.py
```

This writes one line (1–200 characters) to `/output/entry.txt`. Set the
`OUTPUT_DIR` environment variable to write the file somewhere else, for
example `OUTPUT_DIR=/tmp/out python3 main.py`. The program refuses to write
anything outside the 1–200 character gate, so a bad line fails loudly
instead of producing an invalid entry.

## License

MIT — see [LICENSE](LICENSE).
