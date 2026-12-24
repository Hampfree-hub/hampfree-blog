---
title: "The 2026 Delisting Wave: −34.9% P&L vs +6.6% BTC — a Loss Postmortem"
description: "A 2026 delisting wave postmortem: why strategy P&L is −34.90% against BTC at +6.64%, how index-price liquidation works, and what the top-1000 filter removes."
pubDate: '2026-12-24'
category: 'logbook'
draft: false
---

## Introduction

Over 90 days — from 23 September to 22 December 2026 (UTC) — the strategy's cumulative realized P&L reached −34.90%. Bitcoin changed by +6.64% over the same window. The gap is 41.5 percentage points against the strategy. That is underperformance, and it needs to be explained with verifiable numbers rather than softened wording.

The two curves on the card show different natures of movement. The yellow one (BTC change) stays in a corridor near zero and ends the window at +6.64%. The blue one (cumulative P&L) steps downward, and its main drop lands in December — on the dates of forced position closures. After the December low the curve partially recovers.

The taxonomy of losses is essential here: two distinct classes of events are counted. An exogenous shock is a delisting of an instrument, where the exchange closes the position forcibly. An endogenous decay is an outdated strategy logic that had to be closed manually. These classes differ in mechanics, in early signals, and in mitigation, so they are analyzed separately.

The context of the test run matters for an honest reading of the statistics. The run covered assets outside the CoinMarketCap top-1000 — a stress pool with thin liquidity and degraded volume. For that pool a delisting is the standard scenario, so the result is predictably damaged. This is a deliberate part of the testing: the mechanics of delistings and forced closures were studied on stress assets. The focus is now shifted to the top-1000, and the instrument set will likely keep shrinking.

## What happened

### Delistings: exogenous shock

| Asset | Instrument | Delisting (UTC) | Announcement | Reaction window | Entry → close | Spot drop | ROI on margin |
|---|---|---|---|---|---|---|---|
| BLAST | BLASTUSDT perp | 4 Oct 2026, 07:30 | 3 Oct | ~1 day | no card | — | — |
| LYN | LYNUSDT perp | 17 Dec 2026, 09:00 | 16 Dec | ~1 day | 0.000737 → 0.000537 | −27.14% | −135.68% |
| AEON | AEONUSDT perp | 19 Dec 2026, 09:00 | 17 Dec | ~2 days | 0.04812 → 0.01542 | −67.96% | −339.79% |

All three assets are outside the CoinMarketCap top-1000. This is the transitional pool: old listings with thin liquidity and degraded volume, where a delisting is the base scenario rather than an anomaly.

BLAST was already covered in October 2026 in a publication by the VelesCommunityRu community. At the time the event looked like an isolated incident. It is now clear that it was the first wave: LYN and AEON followed.

### Logic decay: endogenous shock

| Logic | What happened | How it was closed |
|---|---|---|
| MRC bots (Mean Reversion Channel) | The mean-reversion logic degraded: support/resistance levels and overbought/oversold zones stopped producing the expected signal distribution | Positions closed manually, under control |
| PRLUSDT | The position sat for 36 days without an exit by logic | Closed manually |

The MRC case is not a delisting. There was no external event: the indicator logic stopped working on the current market, and positions were closed before they turned into an uncontrollable loss. PRLUSDT is a separate precedent, already discussed in the context of [ARGUS 5.3](/en/saga/argus-trading-strategy/): a position without a managed exit lives longer than a strategy assumes.

### Wave context

- Major platforms removed LYN and AEON, citing "non-compliance with standards".
- Other platforms switched off a batch of perps in December: 11, 17, and 23 December.
- One platform removed 34 spot pairs on 18 December.
- BLAST was cleaned in a wave: perp on one platform — 4 October, spot there — 13 October; on another platform — 16 October.

This is a systematic cleanup of dead listings in 2026, not isolated bad luck. The announcement-to-execution windows fit one to two days, and the cleanups run synchronously across several exchanges.

## Why it could not be predicted

The reaction window is minimal. For BLAST, announcement and execution are separated by about a day: 3 October announcement, 4 October 07:30 UTC delisting. For LYN — the same day (announcement 16 December, execution 17 December at 09:00 UTC). For AEON the window is wider — about two days. Within that time a position must be closed manually, and only if the bot delivers the event signal at all.

Perps are switched off before spot. For BLAST this is visible in the dates: the perp on one major platform — 4 October, spot there — 13 October, on another platform — 16 October. By the time the spot pair disappears, the perp position has already been closed forcibly. The spot signal lags as an early indicator.

The contract is removed from trading bots and copy trading. After delisting the instrument disappears from the execution contour: the bot methodologically loses control of the position, because there is nothing left to control. This is not a logic error — it is a broken link between the strategy and the market.

A stop-loss does not protect here. Forced closure is executed by the exchange under its rules, not by the strategy at the stop price. The stop level can be as close as desired — execution still happens at the index price at the moment of delisting.

## The mechanics of the loss

When a perp is delisted, the open position is closed forcibly at the average index price 30 minutes before the delisting. The closing price is an index price, not a market price: it does not depend on where the stop was set or on the last trade in the order book.

![Results card: LYN −135.68%, AEON −339.79%, BTC +6.64% vs cumulative PnL −34.90%](./assets/delisting-wave-lyn-aeon-en.png)

The formula for the reader: **loss on margin = spot drop × leverage**. Verification on the two positions in the card:

- **LYN**: (0.000537 − 0.000737) / 0.000737 = −27.14% on spot. At 5x leverage: −27.14% × 5 = −135.7%; on the card — −135.68%.
- **AEON**: (0.01542 − 0.04812) / 0.04812 = −67.96% on spot. At 5x leverage: −67.96% × 5 = −339.8%; on the card — −339.79%.

An ROI below −100% means the loss exceeded the margin posted for that position: on isolated margin the position is liquidated, on cross margin the difference is deducted from the account balance. So −339.79% is not "a loss 3.4 times larger than invested", but the loss of the entire position margin plus part of the reserve on top.

Now the gap against the benchmark. Cumulative P&L is the realized trading result of the strategy, −34.90%. BTC change is the "just hold bitcoin" benchmark, +6.64%. The 41.5 p.p. difference is not accumulated evenly: the yellow curve oscillates near zero and ends in positive territory, while the blue one loses most of its value in December, on the dates of forced closures on 17 and 19 December.

The contribution of an individual trade to the cumulative P&L is calculated as: **margin share of the position × ROI on margin**. The card records the portfolio total, not a per-trade breakdown, so shares are not replaced with eyeball estimates: exact verification is done from the strategy logs. The leverage arithmetic is fully verifiable, though — both positions in the card match the formula to the second decimal.

Public platform statistics (tradermake.money) for the window: 3 profitable months out of 5, 25% recovered from the low. This does not cancel the gap against the benchmark, but it shows the shape of the curve: drawdown and partial recovery, not a monotonic decline.

![Cumulative profit over 90 days: 3 profitable months out of 5, 25% recovered from the lowest point](./assets/cumulative-90-en.png)

## What has already been done

**Top-1000 CoinMarketCap filter.** Removes the transitional pool — assets outside the top-1000 where delisting is the base scenario. LYN, AEON, and BLAST all fall into this pool.

**Stress test.** The scenario of forced perp closure at the index price with 5x leverage: a position loses its entire margin at a spot drop of 20% or deeper. For the transitional pool such a drop is the normal regime, not a tail event.

**Manual cleanup.** MRC bots were stopped and positions closed under control. PRLUSDT was closed manually after 36 days of holding. This removes endogenous risk rather than reacting to a delisting.

**The "indicator death" procedure.** A periodic audit of bots: if a logic stops producing the expected signal distribution, the bot is taken out of operation before the loss becomes uncontrollable. The MRC case is the first run of this procedure.

## Early signs of a delisting

- **Removal from Earn and margin products 4–8 weeks** before delisting. Product support is withdrawn before the contract itself.
- **Perps are switched off before spot.** For BLAST the gap is 9 days between the perp (4 October) and spot (13 October).
- **Synchronous cleanups across several exchanges** — a signal of a systematic process, not an isolated error. One platform on 18 December (34 pairs), others on 11/17/23 December: the same process.

Monitoring checklist for the transitional pool:

- [ ] The asset is absent from exchange Earn or margin products
- [ ] Volume and order-book depth decline for several weeks in a row
- [ ] A delisting or status-change announcement appeared
- [ ] Similar cleanups run on other exchanges in the same dates
- [ ] Leverage on the instrument was reduced or margin was restricted

Indicator diagnostics of a dying asset rest on the same logic. Channel compression and volatility loss are visible in [Bollinger Bands](/en/saga/bollinger-bands/), volume outflow in [MFI](/en/saga/mfi-money-flow-index/), fading momentum in [ROC](/en/saga/roc-rate-of-change/), and sticking near the lower range boundary in [Williams %R](/en/saga/williams-r-oscillator/). None of these indicators predicts a delisting, but together they show that an asset has stopped being alive long before the announcement.

## Conclusions and follow-up

**What the top-1000 filter genuinely reduces.** The frequency of entering assets for which a delisting is the base scenario: thin liquidity, degraded volume, no product support. This is exactly the class of risk it removes.

**What the filter does not reduce.** The risk of a delisting of an asset formally inside the top-1000. The risk of endogenous logic decay — it is not about listings at all. The risk of index-price closure with leverage: at 5x even a moderate spot drop consumes the margin.

**Next step** — testing narrower filters: top-500 and top-300. The hypothesis: narrowing the pool further reduces the frequency of exogenous shocks, but raises the adaptation cost — fewer instruments, fewer signals.

**Pool composition.** The focus is shifted to the CoinMarketCap top-1000; assets from the transitional pool are being removed from the test contour, and some instruments will likely be dropped. Statistics on stress assets are predictably weaker — that is the price of studying delisting mechanics on live examples.

**Bot audit** continues under the "indicator death" procedure. The next report on filter results — in 4 weeks, on 19 January 2027.

## Risks

Trading financial markets with leverage carries the risk of partial or total loss of capital. Forced position closure during delisting happens at the index price and is not controlled by the strategy. Technical analysis and filters do not guarantee profits, and past results are not an indicator of future returns.

## Summary

Over 90 days the strategy lost 34.90% against +6.64% for bitcoin. The 41.5 p.p. gap is explained by two classes of events: forced closures of perps on delistings of assets outside the top-1000 (BLAST, LYN, AEON) and manual closure of outdated MRC logic and the PRL position. The leverage arithmetic is verifiable: −27.14% × 5 = −135.68% for LYN and −67.96% × 5 = −339.79% for AEON. The tests ran on stress assets, so the damaged statistics are expected; the top-1000 filter removes the transitional pool, and the adaptation cost is a narrower instrument set plus the move to top-500 and top-300 tests.

## FAQ

**Why can't P&L of −34.90% be compared directly with BTC change?**

These are different quantities: P&L is the realized result of a trading strategy with leverage, while BTC change is a passive benchmark. The 41.5 p.p. gap is underperformance, and its cause is specific events — forced closures on delistings and outdated logics — not a calculation error.

**What happens to a perp position when it is delisted?**

The exchange closes the position forcibly at the average index price 30 minutes before the delisting. The stop-loss is not involved: the closing price is an index price, and the contract is removed from trading bots and copy trading.

**Why was ROI on margin −339.79% when the price fell by 67.96%?**

Because 5x leverage multiplies the price move: −67.96% × 5 = −339.8%. The loss exceeds the margin posted for the position, and the difference is covered from the account balance.

**Does the top-1000 filter solve the delisting problem entirely?**

Not entirely. The filter removes the transitional pool — assets outside the top-1000 where delisting is the base scenario. It does not remove the risk of a delisting of a top-1000 asset, nor the risk of a strategy logic decay.

**Why were the MRC bots closed manually rather than counted as a delisting?**

There was no delisting: the mean-reversion logic stopped producing the expected signal distribution on the current market. Positions were closed under control, by the audit decision — this is an endogenous risk, not an external shock.
