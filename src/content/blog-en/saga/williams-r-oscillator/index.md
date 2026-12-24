---
title: "Williams %R: range oscillator for precise entry timing in crypto"
description: "Williams %R breakdown: a range oscillator for divergence detection and precise entry timing, and how it works as a fast confirmation filter in a layered system"
pubDate: '2026-12-23'
category: 'compass'
draft: false
---

## Introduction

In the series of technical indicator articles, trend filters (Keltner Channel), price oscillators (RSI, Vortex, ADX), volatility bands (Bollinger Bands), volume tools (MFI), and momentum indicators (ROC) have been covered. But there is a class of oscillators that combines price range with closing position — and reacts to a range shift earlier than smoothed indicators.

This class is range oscillators. The most well-known is Williams %R, developed by Larry Williams in 1973.

Williams %R measures where the current closing price sits relative to the high–low range over a chosen period. Unlike RSI, which shows the speed of price change, Williams %R answers the question: "Is price near the top or bottom of its recent range?"

## History and Calculation

Williams %R was developed by Larry Williams and published in 1973 in *How I Made $1,000,000 Trading Commodities Last Year*. The indicator builds on the idea behind George Lane's Stochastic Oscillator — where the close sits within the high–low range — but on an inverted scale from 0 to -100. Over time, Williams %R became widely used independently under the name "Williams %R" or "WILLIAMS_R."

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

## The Role of Williams %R in a Layered System

Williams %R is a fast confirmation filter on a lower timeframe. It does not smooth movement and shows where the close sits relative to the range extremes, so it is convenient for checking whether price movement has been exhausted to the downside or upside.

In a layered system, indicators are assigned roles: the higher timeframe sets the oversold or overbought context (for example, [Bollinger Bands](/en/saga/bollinger-bands/) or the [Keltner Channel](/en/saga/keltner-channel/)), the middle one provides volume or momentum confirmation ([MFI](/en/saga/mfi-money-flow-index/), [ROC](/en/saga/roc-rate-of-change/)), and the lower one serves as an entry trigger ([RSI](/en/saga/rsi-indicator/), Williams %R). Williams %R is used specifically as the lower filter.

The condition for Williams %R as a filter:

```
williams_r(14) < -80
```

A value below -80 means the price is in the bottom 20% of its 14-period range. This is not a buy signal — it is a signal that price has reached a statistical extreme relative to recent movement.

Williams %R does not define the higher-timeframe context and does not confirm volume — those are jobs for other layers of the system. It answers only one question: is price in an extreme zone of the range. Because the checks are sequential, each next filter is evaluated only after the previous one has passed.

The specific configuration of the layered system — timeframes, parameters, and verification order — is covered in a separate article.

### Difference from Stochastic Oscillator

Williams %R is mathematically related to the Stochastic Oscillator (Stoch) but uses a different scale. Stoch normalises to 0–100, Williams %R to 0 to -100. The Stoch formula uses an average over K periods; Williams %R does not.

Stoch often requires a 5-period fast line and a 3-period slow line. Williams %R works with a single parameter — a period of 14 — which simplifies tuning.

## Williams %R in Crypto Markets

Crypto markets move faster than traditional ones, and that affects how Williams %R behaves:

- **Extremes persist.** On crypto markets, a trend impulse keeps Williams %R near zero or near -100 longer than on equities: the indicator can stay in the upper or lower zone for weeks. A cross of -80 in such a phase is not a reversal but a sign of strong momentum.
- **Levels are conditional.** A value of -85 can be ordinary noise for a liquid asset and the edge of the range for a thin altcoin. The -80/-20 thresholds are calibrated against the historical distribution of Williams %R for the specific pair.
- **Lower timeframes are noisy.** On a 1-minute chart, Williams %R crosses -80 and -20 on every pullback. That is why the indicator is used as a lower confirmation filter: a signal is accepted only after checking the higher-timeframe context.
- **The period sets the character.** A short period (5–7) makes Williams %R sensitive to individual candles; a long one (20–28) smooths noise but lags in reacting to a reversal.

Adaptation for crypto: period 14 remains the working choice for most pairs, thresholds are checked against the instrument's history, and the signal is confirmed by higher-timeframe context.

## Risks

Investing in cryptocurrencies and related instruments involves risks. Technical analysis does not guarantee profits, and past results are not indicative of future performance. Trading on financial markets can result in the loss of capital.

## Summary

Williams %R is a range oscillator that measures where the close sits relative to the high–low range over a chosen period. In a layered system, it acts as the lower confirmation filter: it shows that price has reached a statistical extreme but does not define the trend and does not confirm volume. Williams %R's primary standalone signal is divergence; because extremes on crypto markets are frequent and persistent, the indicator needs confirmation from other layers of the system.

## FAQ

**How does Williams %R differ from RSI?**

RSI measures the speed of price change and smooths it through a 14-period average. Williams %R measures price position in the high–low range and reacts to every candle without smoothing. RSI uses a 0–100 scale; Williams %R uses an inverted scale from 0 to −100.

**Why are Williams %R values negative?**

The minus sign is a quirk of Larry Williams' formula. He designed it so that −100 corresponds to the range minimum and 0 to the maximum. This is an inverted scale compared to most oscillators. Values of −80 and below indicate oversold territory; −20 and above indicate overbought territory.

**Can Williams %R be used without other indicators?**

Williams %R can be used on its own to find extremes and divergences. However, it does not define trend context and does not confirm volume, so in a layered system it is more effective as one of the filters in a sequential check.

**What is Williams %R divergence and how to read it?**

Divergence is a gap between price direction and indicator direction. Bullish divergence: price makes a lower low, Williams %R makes a higher low. Bearish divergence: price makes a higher high, Williams %R makes a lower low. Williams %R divergence is considered an early signal because the indicator does not smooth changes and reacts to range narrowing instantly.

**What are the typical mistakes when working with Williams %R?**

The most common is reading every cross of −80 or −20 as an entry signal: on crypto markets the indicator can stay in an extreme zone for a long time while the trend continues. The second is using Williams %R without higher-timeframe context and volume confirmation. The third is picking thresholds by eye: for thin assets, the −80/−20 levels should be calibrated against the historical distribution. The fourth is expecting Williams %R to forecast direction on its own: it measures position within the range, not the trend.
