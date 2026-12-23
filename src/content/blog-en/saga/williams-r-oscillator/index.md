---
title: "Williams %R: momentum oscillator for precise entry timing"
description: "Williams %R breakdown: a range oscillator for divergence detection and precise entry timing, integrated into a layered system with Bollinger Bands, MFI, and ROC"
pubDate: '2026-12-23'
category: 'compass'
draft: true
---

## Introduction

In the series of technical indicator articles, trend filters (Keltner Channel), price oscillators (RSI, Vortex, ADX), volatility bands (Bollinger Bands), volume tools (MFI), and momentum indicators (ROC) have been covered. But there is a class of oscillators that combines price range with closing position — and provides more precise entry timing than any of these tools in isolation.

This class is range oscillators. The most well-known is Williams %R, developed by Larry Williams in 1987.

Williams %R measures where the current closing price sits relative to the high–low range over a chosen period. Unlike RSI, which shows the speed of price change, Williams %R answers the question: "Is price near the top or bottom of its recent range?"

## History and Calculation

Williams %R was developed by Larry Williams — a trader and author of *How I Made $1,000,000, Lost $1,000,000* (1984). The indicator was introduced as part of the Stochastic Oscillator system but later became widely used independently under the name "Williams %R" or "WILLIAMS_R."

It is a range-position oscillator: it shows where the close sits relative to the extremes over a period. If the close is near the maximum, the indicator approaches zero. If near the minimum, it approaches −100.

Williams %R calculation follows three steps:

### 1. Period Range

Over the default 14-bar lookback, the highest high and lowest low are identified:

```
highest_high = max(high[0], high[1], ..., high[13])
lowest_low = min(low[0], low[1], ..., low[13])
period_range = highest_high - lowest_low
```

where high and low are the candle prices over the last 14 periods.

### 2. Close Position

```
close_to_low = highest_high - close
```

The difference between the highest high and the current closing price. If the close equals the high, the difference is zero.

### 3. Williams %R

```
williams_r = -(period_range - close_to_low) / period_range * 100
```

An equivalent, more readable form:

```
williams_r = -(highest_high - close) / (highest_high - lowest_low) * 100
```

The minus sign is a quirk of Williams' formula. It makes −100 correspond to the range minimum and 0 to the maximum — an inverted scale.

### Worked example

Assume the highest high over the last 14 periods was 110, the lowest low was 90, and the current close is 95. Then:

```
period_range = 110 - 90 = 20
williams_r = -(110 - 95) / 20 * 100 = -75
```

If the close rises to 108:

```
williams_r = -(110 - 108) / 20 * 100 = -10
```

A value of −10 means the close is in the top 10% of the 14-period range. A value of −75 means it is in the bottom 25%.

## How Williams %R Differs from RSI and MFI

All three indicators measure momentum and have a fixed value range. But each does it differently:

| Parameter | RSI | MFI | Williams %R |
|-----------|-----|-----|-------------|
| Input data | price only | price + volume | price (high, low, close) |
| Measures | price change speed | capital pressure | price position in range |
| Value range | 0–100 | 0–100 | 0 to −100 |
| Key signal | overbought/oversold zones | divergence, volume confirmation | −20/−80 cross, divergence |
| Sensitivity to extremes | moderate (smoothing) | moderate (volume filters noise) | high (reacts to every candle) |

RSI and MFI normalise momentum: the result always sits within 0–100. Williams %R uses an inverted scale: 0 is the range maximum, −100 is the minimum. This is not just a matter of convenience — the inverted scale changes the interpretation logic.

RSI < 30 means oversold. Williams %R < −80 means oversold. RSI > 70 means overbought. Williams %R > −20 means overbought. The zones are shifted and mirrored.

Williams %R is also more sensitive to individual candles. RSI smooths changes through a 14-period average. Williams %R compares the current close to the absolute high and low over the period — a single strong candle can sharply change the value.

![BTCUSDT daily chart with Williams %R (period 14) in the lower panel: price in the 46,648–48,144 range, %R at −38.08, highlighted with a yellow box](./assets/WPR\ BTC\ en.png)

### Divergence — Williams %R's Primary Signal

Divergence between price and Williams %R is the indicator's most reliable signal.

**Bullish divergence:** price makes a lower low, Williams %R makes a higher low. The downward move occurs on a narrowing range — each new step down is weaker than the previous one.

**Bearish divergence:** price makes a higher high, Williams %R makes a lower low. The rally continues, but the range expansion narrows — buyers are losing strength.

Williams %R divergence is considered an earlier signal than RSI divergence because Williams %R does not smooth changes. It reacts to range narrowing instantly, while RSI may hold an overbought value for several more periods.

## How Williams %R Works in the System

In the multi-layer entry system, Williams %R(14) on the 15-minute timeframe acts as the third filter: between the 1h context and the 5m trigger.

Verification order in the system:

1. **1h — Bollinger Bands:** price below the lower band — oversold context. See [Bollinger Bands](/en/saga/bollinger-bands/).
2. **30m — MFI(14):** value below 20 — selling pressure confirmed by volume. See [MFI indicator](/en/saga/mfi-money-flow-index/).
3. **15m — Williams %R(14):** value below −80 — price in the bottom 20% of its range. This is the third filter, between context and trigger.
4. **5m — RSI(14):** value below 30 — momentum confirmed, entry condition met. See [RSI](/en/saga/rsi-indicator/).

The condition for Williams %R at the third step:

```
williams_r(14) < -80 on 15m
```

A value below −80 means the price is in the bottom 20% of its 14-period range. This is not a buy signal — it is a signal that price has reached a statistical extreme relative to recent movement.

At this stage Williams %R does not define context (that is Bollinger's job) and does not confirm volume (that is MFI's job). It answers only one question: is price in an extreme zone of the range. Because the checks are sequential, each next filter is evaluated only after the previous one has passed.

### Difference from Stochastic Oscillator

Williams %R is mathematically related to the Stochastic Oscillator (Stoch) but uses a different scale. Stoch normalises to 0–100, Williams %R to 0 to −100. The Stoch formula uses an average over K periods; Williams %R does not.

In the system, Stoch often requires a 5-period fast line and a 3-period slow line. Williams %R works with a single parameter — a period of 14 — which simplifies tuning.

## Williams %R in Crypto Markets

Crypto markets move faster than traditional ones, and that affects how Williams %R behaves:

- **Frequent extremes.** On crypto markets, Williams %R may spend more time beyond −80/−20 than on equities. Sharp moves create extremes that do not always lead to reversals.
- **No fixed levels.** A value of −85 can be ordinary noise for one asset and an entry signal for another. Thresholds are selected from the historical distribution of Williams %R for the specific instrument.
- **Noise on lower timeframes.** On a 5-minute chart, Williams %R often crosses −80 without any subsequent move. That is why the system uses Williams %R on 15m, not on 5m.
- **The period matters.** A short period makes Williams %R sensitive to individual candles; a long one smooths momentum but lags.

Adaptation for crypto: period 14 as a compromise between sensitivity and noise, threshold testing on historical data before use, and mandatory confirmation of the signal on a lower timeframe.

## Risks

Investing in cryptocurrencies and related instruments involves risks. Technical analysis does not guarantee profits, and past results are not indicative of future performance. Trading on financial markets can result in the loss of capital.

## Summary

Williams %R is a range oscillator that measures where the close sits relative to the high–low range over a chosen period. In the system, it works as the third filter on 15m: after the Bollinger context on 1h and volume confirmation from MFI on 30m, it checks whether price is in a statistical extreme. Williams %R's primary signal is divergence, but because of frequent extremes on crypto markets, it needs confirmation from other filters.

## FAQ

**How does Williams %R differ from RSI?**

RSI measures the speed of price change and smooths it through a 14-period average. Williams %R measures price position in the high–low range and reacts to every candle without smoothing. RSI uses a 0–100 scale; Williams %R uses an inverted scale from 0 to −100.

**Why are Williams %R values negative?**

The minus sign is a quirk of Larry Williams' formula. He designed it so that −100 corresponds to the range minimum and 0 to the maximum. This is an inverted scale compared to most oscillators. Values of −80 and below indicate oversold territory; −20 and above indicate overbought territory.

**Can Williams %R be used without other indicators?**

Williams %R can be used on its own to find extremes and divergences. However, it does not define trend context and does not confirm volume, so in a system it is more effective as one of the filters in a sequential check.

**What is Williams %R divergence and how to read it?**

Divergence is a gap between price direction and indicator direction. Bullish divergence: price makes a lower low, Williams %R makes a higher low. Bearish divergence: price makes a higher high, Williams %R makes a lower low. Williams %R divergence is considered an early signal because the indicator does not smooth changes and reacts to range narrowing instantly.

**What are the typical mistakes when working with Williams %R?**

The most common is trading on Williams %R alone without context and volume confirmation. The second is reading every cross of −80 or −20 as an entry signal. On crypto markets, the indicator may spend significant time in extreme zones without a subsequent reversal. The third is using Williams %R on too short a timeframe, where the indicator is noisy and often crosses levels without a subsequent move.
