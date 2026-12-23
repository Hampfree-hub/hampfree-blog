---
title: "ROC (Rate of Change): price momentum without absolute price levels"
description: "ROC breakdown: how to measure the speed of price change, use it for entry timing, tell it apart from RSI and MFI, and fit it into a layered entry system."
pubDate: '2026-12-17'
category: 'compass'
draft: false
---

## Introduction

Rate of Change (ROC) is one of the foundational momentum indicators. It shows how much price has changed, in percent, over a chosen number of periods. Unlike RSI and MFI, ROC is not bounded by a fixed range: its centre is the zero line, and its amplitude depends on the asset and the timeframe.

That is both a strength and a weakness. ROC does not squeeze the picture into a 0–100 scale, so it is equally sensitive to a weak reversal and to a strong trend. But it has no universal overbought levels — thresholds have to be tuned to the specific instrument.

In a layered system, ROC(14) can serve as a momentum filter on a lower timeframe. The indicator answers whether the rate of price change has turned, not where price will go next.

## Calculation

The ROC formula compares the current closing price with the closing price n periods ago:

```
roc = ((close - close_n) / close_n) * 100
```

where close is the current candle's closing price and close_n is the closing price n periods ago.

An equivalent form gives the same result:

```
roc = (close / close_n - 1) * 100
```

The period n sets the comparison depth. Most implementations use a period of 14 — the same as RSI, ADX, MFI, and Vortex, which makes signals across timeframes easier to compare.

### Worked example

Assume the closing price 14 candles ago was 100 and the current close is 110. Then:

```
roc = ((110 - 100) / 100) * 100 = 10
```

If the current close drops to 92, the result is negative:

```
roc = ((92 - 100) / 100) * 100 = -8
```

The sign shows the direction of change, the magnitude shows its strength. The zero line means price has returned to its value n periods ago.

## How ROC Differs from RSI and MFI

All three indicators measure momentum, but each does it differently:

| Parameter | RSI | MFI | ROC |
|-----------|-----|-----|-----|
| Input data | price only | price + volume | price only |
| Measures | price change strength on a 0–100 scale | capital pressure on a 0–100 scale | rate of price change in percent |
| Value range | 0–100 | 0–100 | unbounded, centred on 0 |
| Key signal | overbought and oversold zones | divergence, volume confirmation | zero-line cross, divergence |
| Levels | 80/20, 85/15 for crypto | 80/20, 85/15 for crypto | tuned to the asset |

RSI and MFI normalise momentum: the result always sits within 0–100, so overbought and oversold levels apply to different assets with almost no tuning. ROC normalises nothing — it reports the percentage change directly.

The practical consequence follows from this. ROC is better for comparing momentum over time on a single asset: a move from 5% to 12% means acceleration. For comparing different assets, ROC is less convenient: 10% on a volatile instrument and 10% on a calm one are entirely different events.

ROC also differs from RSI mathematically. RSI compares average positive and negative price changes over a period and smooths them. ROC compares only two points — the current price and the price n periods ago. As a result, ROC reacts faster to a sharp move, but it also carries more noise.

## Divergence — ROC's Primary Signal

Divergence between price and ROC shows a gap between the direction of the move and its speed.

**Bullish divergence:** price makes a lower low, ROC makes a higher low. The downward move is losing speed: each next step down is weaker than the previous one, and selling pressure is fading.

**Bearish divergence:** price makes a higher high, ROC makes a lower high. The rally continues on inertia, but its speed is falling — buyers are losing strength.

ROC divergence is considered an early signal: the rate of price change turns before price itself. But an early signal is not a guarantee. Divergence can form several times in a row before the move actually reverses. That is why the system treats it as a reason to check, not as a standalone reason to enter.

## The Role of ROC in a Layered System

ROC is a fast momentum filter on a lower timeframe. It does not smooth movement and measures the rate of price change directly, so it is convenient for checking whether the speed of a decline or a rally has turned.

In a layered system, indicators are assigned roles: the higher timeframe sets the oversold or overbought context (for example, [Bollinger Bands](/en/saga/bollinger-bands/) or the [Keltner Channel](/en/saga/keltner-channel/)), the middle one provides volume or price confirmation ([MFI](/en/saga/mfi-money-flow-index/), [RSI](/en/saga/rsi-indicator/)), and the lower one serves as an entry trigger ([Vortex](/en/saga/vortex-oscillator/), [RSI](/en/saga/rsi-indicator/)). ROC is used specifically as the momentum filter.

The condition for ROC as a filter:

```
roc(14) > 0
```

A positive value means price has risen relative to its value 14 candles ago — the downward momentum has slowed or flipped upward. If ROC stays negative, the speed of the decline persists and the signal is ignored.

ROC does not define the higher-timeframe context and does not confirm volume — those are jobs for other layers of the system. It answers only one question: has the speed of the move turned. Because the checks are sequential, each next filter is evaluated only after the previous one has passed.

The specific configuration of the layered system — timeframes, parameters, and verification order — is covered in a separate article.

## ROC in Crypto Markets

Crypto markets move faster than traditional ones, and that affects how ROC behaves:

- **Base effect.** ROC compares the current price with the price n periods ago. If the base sits at a local extreme, the indicator produces a sharp spike even when the move itself was moderate. A single ROC peak is therefore not always trend acceleration.
- **No fixed levels.** A value of +15% can be ordinary noise for one asset and an extreme for another. Overbought and oversold thresholds are chosen from the historical distribution of ROC for that instrument.
- **Noise on lower timeframes.** On a 5-minute chart ROC often crosses the zero line without any subsequent move. That is why a ROC signal is checked on a higher timeframe or confirmed by another layer of the system.
- **The period matters.** A short period makes ROC sensitive to individual candles; a long one smooths momentum but lags.

Adaptation for crypto: period 14 as a compromise between sensitivity and noise, threshold testing on historical data before use, and mandatory confirmation of the signal on a lower timeframe.

## Risks

Investing in cryptocurrencies and related instruments involves risks. Technical analysis does not guarantee profits, and past results are not indicative of future performance. Trading on financial markets can result in the loss of capital.

## Summary

ROC measures the rate of price change in percent and has no fixed range. In a layered system, ROC(14) serves as the momentum filter: after the higher-timeframe context and volume confirmation, it checks whether the rate of the move has turned. The indicator's primary signal is divergence, but because of the base effect and the absence of universal levels, ROC needs confirmation from other filters.

## FAQ

**How does ROC differ from RSI?**

RSI compares average positive and negative price changes over a period and normalises the result to 0–100. ROC compares only two points — the current price and the price n periods ago — and reports the change in percent with no upper or lower bound. ROC therefore reacts faster but has no universal overbought or oversold levels.

**Why does ROC have no overbought or oversold levels?**

ROC's range is unbounded: the value depends on the asset's volatility and the chosen period. The same percentage change can be noise for one instrument and an extreme for another. Thresholds are selected from the historical distribution of ROC for the specific asset.

**Can ROC be used without other indicators?**

ROC can be used on its own to gauge momentum and find divergences. However, it does not define trend context and does not confirm volume, so in a layered system it is more effective as one of the filters in a sequential check.

**What is the base effect in ROC?**

ROC compares the current price with the price n periods ago. If the base sits at a local extreme, the indicator produces a sharp spike even when the move itself was moderate. A single ROC peak therefore does not always mean trend acceleration.

**What are the typical mistakes when working with ROC?**

The most common is searching for universal overbought and oversold levels without accounting for asset volatility. The second is trading on ROC alone without context and volume confirmation. The third is reading a single peak as trend acceleration without checking the base effect. The fourth is using ROC on too short a timeframe, where the indicator is noisy and often crosses the zero line without a subsequent move.
