---
title: "MFI Indicator: volume oscillator for precise entry and reversal timing"
description: "Money Flow Index breakdown: how volume complements RSI, flow calculation, divergence signals for early reversal detection, and adaptive crypto levels."
pubDate: '2026-12-17'
category: 'compass'
draft: false
---

## Introduction

In the series of technical indicator articles, trend filters (Keltner Channel), price oscillators (RSI, Vortex, ADX), and volatility bands (Bollinger Bands) have been covered. But there is a class of indicators that combines price momentum with volume — and provides a more complete picture than any of these tools in isolation.

This class is volume oscillators. The most well-known is the Money Flow Index (MFI).

MFI measures buyer and seller pressure by considering not only price but also trading volume. Unlike RSI, which looks exclusively at price changes, MFI answers the question: "Is the price movement backed by real capital?"

## History and Calculation

MFI was developed by Gene Quong and Avrum Soudack and first published in *Technical Analysis of Stocks & Commodities* magazine in 1989. It is a price-volume oscillator: it combines price momentum with trading volume. The term "Money Flow Index" later became standard in practice.

The core idea: if price rises but volume declines, the move is unconfirmed by capital. This is an early signal that the trend is losing strength.

MFI calculation follows five steps:

### 1. Typical Price

For each candle, the arithmetic mean of high, low, and close is calculated:

```
typical_price = (high + low + close) / 3
```

where high, low, close are the candle prices for the period.

This is not a simple closing-price average — it accounts for the full candle range.

### 2. Raw Money Flow

```
raw_money_flow = typical_price * volume
```

Volume is multiplied by the typical price — yielding the dollar amount traded during the period.

### 3. Positive and Negative Flow

The typical price of the current candle is compared to the previous candle:

- If `typical_price > previous_typical_price` → positive flow = raw_money_flow
- If `typical_price < previous_typical_price` → negative flow = raw_money_flow
- If equal → both are zero

### 4. Money Ratio

Over the default 14-period lookback, positive and negative flows are summed:

```
mf_ratio = sum(positive_money_flow, 14) / sum(negative_money_flow, 14)
```

If negative flow equals zero (all candles in 14 periods were bullish), the ratio is treated as infinite.

### 5. Money Flow Index

```
mfi = 100 - (100 / (1 + mf_ratio))
```

The formula scales the ratio to a 0–100 range. At mf_ratio = 1 (equal pressure), MFI = 50. Strong positive flow pushes MFI toward 100; dominant negative flow pushes it toward 0.

## How MFI Differs from RSI

RSI and MFI share the same mathematical structure — both use a ratio-scaling formula to produce a 0–100 output. But there is a key difference:

| Parameter | RSI | MFI |
|-----------|-----|-----|
| Input data | price only | price + volume |
| Measures | price change speed | capital pressure |
| Divergence signal | price rises, RSI falls | price rises, MFI falls |
| False signals in ranging markets | more frequent | fewer (volume filters noise) |

RSI is a price oscillator. MFI is a capital flow oscillator. When price breaks resistance but volume does not increase, RSI will show overbought conditions while MFI may remain in neutral territory. This means: price rose on low volume, and the move is unconfirmed by capital.

### Divergence — MFI's Primary Signal

Divergence between price and MFI is the indicator's most reliable signal.

**Bullish divergence:** price makes a lower low, MFI makes a higher low. This means the downward move is occurring on declining volume — sellers are exiting, capital pressure is easing.

**Bearish divergence:** price makes a higher high, MFI makes a lower high. Buyers are exhausted, the rally is unconfirmed by capital.

Unlike RSI, MFI divergence is considered more significant because volume is a harder metric to manipulate. Price can be moved by large players, but volume reflects actual transactions.

## The Role of MFI in a Layered System

MFI serves as a volume-confirmation filter. Default parameters: period = 14, overbought/oversold levels = 80/20.

The condition for MFI as a filter:

```
mfi(14) < 20
```

MFI below 20 — asset in oversold territory, confirmed by volume. This strengthens the signal from price indicators: MFI shows that the oversold condition is not only price-based but volume-backed. Capital actively sold, and this was not a false breakdown.

In a layered system, indicators are assigned roles: the higher timeframe sets the oversold or overbought context (for example, [Bollinger Bands](/en/saga/bollinger-bands/) or the [Keltner Channel](/en/saga/keltner-channel/)), the middle one provides volume or momentum confirmation ([MFI](/en/saga/mfi-money-flow-index/), [ROC](/en/saga/roc-rate-of-change/)), and the lower one serves as an entry trigger ([RSI](/en/saga/rsi-indicator/), [Vortex](/en/saga/vortex-oscillator/)). MFI is used specifically as the volume filter.

MFI does not define the higher-timeframe context and does not measure price momentum — those are jobs for other layers of the system. It confirms that the oversold condition set by price has volume backing.

The specific configuration of the layered system — timeframes, parameters, and verification order — is covered in a separate article.

## Why MFI Is Better Suited for Crypto Than Equities

In traditional equities, volume is a relatively stable metric. In crypto, it changes exponentially: during panic events, volume can increase significantly compared to a normal day.

This makes MFI in crypto more sensitive to extremes. Levels 80/20 work reliably in equities; in crypto, MFI may spend more time beyond these levels.

Adaptation: for cryptocurrency timeframes below 1 hour, levels 85/15 are recommended instead of 80/20. This reduces false signals on low timeframes where volume spikes are common.

## Risks

Investing in cryptocurrencies and related instruments involves risks. Technical analysis does not guarantee profits, and past results are not indicative of future performance. Trading on financial markets can result in the loss of capital.

## Summary

MFI is a volume oscillator that measures capital pressure, not just the speed of price change. In a layered system, it works as a volume-confirmation filter: when price indicators point to oversold or overbought conditions, MFI checks whether the move is backed by capital. MFI's primary signal is divergence between price and the indicator, which in crypto requires adaptive levels (85/15) due to extreme volume volatility.

## FAQ

**Why is MFI called the "volume RSI"?**

Because both formulas are identical in structure: a ratio of summed values, scaled to 0–100. The difference is in the numerator: RSI uses price change, MFI uses money flow (typical price × volume).

**Does MFI signal reversals before RSI?**

Not always earlier, but more reliably. MFI accounts for volume, which exhausts before price reverses. MFI divergence is a stronger signal than RSI divergence because volume is harder to fake.

**Can MFI be used without other indicators?**

Yes, MFI works independently for finding divergences and overbought/oversold zones. However, in a layered system it is more effective as a confirmation filter — it does not define trend context and does not provide precise entry timing.

**Why use 85/15 levels for crypto?**

Crypto markets have more extreme volume spikes. MFI frequently exceeds 80 and drops below 20 on short timeframes without a subsequent reversal. Levels 85/15 reduce false signal frequency while maintaining sensitivity to genuine reversals.

**What are the typical mistakes when working with MFI?**

The most common is trading on MFI alone without confirmation from other indicators. MFI shows capital pressure but does not define trend context. The second mistake is using 80/20 levels on short timeframes (below 1 hour), where volume spikes create noise. The third is treating divergence as a guaranteed signal without price confirmation.
