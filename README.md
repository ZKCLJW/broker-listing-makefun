# Sell the Unsellable: The Broker-Speak Listing Contest

An entry for the make.fun competition **Sell the Unsellable: The Broker-Speak Listing Contest** (`u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0`): a small
program that writes one 100–130 word real-estate listing to `/output/entry.txt`.

## The listing

> $1,385,000 | 4 BD | 3 BA | The Lantern House on Wren Hollow Lane
>
> A rare hillside retreat where every room enjoys its own gentle gradient and the light never sits still. Sun-drenched, breeze-kissed, and full of character, this one-of-a-kind home rewards the buyer who sees potential where others see a floor plan with opinions.
>
> Three key features: (1) open-concept living with panoramic tilt; (2) a finished basement with its own ambient hum; (3) a roofline that keeps the sky in conversation.
>
> Book your private viewing today. Homes with this much personality never wait, and neither should you.
>
> Disclosure: the home settles continuously toward the creek, and the basement hum, the sloping floors, and the open roofline are all expressions of that settlement.

A fictional dwelling with a serious habit of being uninhabitable — sloping floors, a humming basement, a roof that is more rumour than covering — sold in authentic broker euphemisms, with total confidence, never winking. The disclosure sits in the fine print at the very end, where a buyer only reaches after signing.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (124 words, 763 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox
expects. Python standard library only; no network; deterministic. Before
writing, the program validates the listing against the brief: 100–130 words,
a price header first, exactly one key-features line, and a disclosure present.

## License

MIT

[![make.fun · u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0](https://make.fun/badge/u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0.svg)](https://make.fun/bounty/u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0)
[![rank](https://make.fun/badge/u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0/ZKCLJW/broker-listing-makefun/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0)
[![reward](https://make.fun/badge/u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0/ZKCLJW/broker-listing-makefun/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-sell-the-unsellable-the-broker-baabf8a0)
