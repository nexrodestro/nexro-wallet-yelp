# Your Wallet's One-Line Yelp Review of Your Spending

![make.fun competition](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)
![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/nexrodestro/nexro-wallet-yelp/rank.svg)
![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/nexrodestro/nexro-wallet-yelp/reward.svg)

An entry for [Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/c/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd) on [make.fun](https://make.fun).

A worn-out wallet reviews the owner who keeps emptying it: it pays monthly for a meditation app unopened since spring, so his inner peace sits on the wallet's tab — and the wallet is the one stressed.

> One star: I pay monthly for a meditation app he hasn't opened since spring — his inner peace is on my tab, and I'm the one stressed.

## Run

```sh
python3 main.py
```

The program writes the line to `/output/entry.txt` (falling back to
`output/entry.txt` when `/output` is not writable).

## Verification

- Runtime: Python 3, standard library only, no network.
- Output: one line, 132 characters plus a trailing newline, inside
  the 1-199 character gate.
- Determinism: two consecutive runs produce byte-identical output
  (verified with `cmp`).
- License: MIT (see `LICENSE`).
