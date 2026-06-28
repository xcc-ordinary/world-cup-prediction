# 🌍 World Cup Prediction Skill

A Claude Code skill that turns Claude into a data-driven World Cup football analyst. Not "I think Brazil will win" — real data, systematic analysis, visual outputs.

## What It Does

| Capability | Description |
|---|---|
| **Single Match Prediction** | Win/draw/loss probabilities, predicted score, key factors, confidence level |
| **Full Tournament Simulation** | Group stage → knockout bracket → champion probability ranking |
| **Historical Backtesting** | Validate prediction accuracy against past World Cups (2018, 2022) |
| **Interactive Bracket HTML** | Shareable, standalone HTML visualization of the knockout tree |
| **Pre-match Deep Analysis** | Team form, H2H records, FIFA/ELO rankings, betting odds comparison |

## How It Works

```
Your question → Determine type (single/tournament/backtest)
              → WebFetch data from Wikipedia + ELO + betting odds
              → 6-factor weighted model (H2H 15% + Form 25% + Rankings 20% + Experience 10% + Odds 20% + Special 10%)
              → Structured prediction report
              → (Optional) Interactive HTML bracket
```

## Quick Examples

```
"预测一下巴西对荷兰"          → Single match prediction
"2026谁夺冠"                  → Full tournament + bracket HTML
"回测2018"                    → Accuracy validation
"德国队今年强不强"             → Team strength analysis
```

## File Structure

```
world-cup-prediction/
├── SKILL.md                     # Main skill definition
├── README.md
├── scripts/
│   ├── elo_calculator.py        # ELO win probability calculator
│   └── fetch_worldcup_data.py   # Wikipedia data scraper
└── references/
    ├── data_sources.md           # 11 data source URLs + strategies
    └── prediction_model.md       # Full math: 6-factor model, Brier Score, backtesting
```

## Installation

Copy the `world-cup-prediction/` folder into `~/.claude/skills/`:

```bash
cp -r world-cup-prediction ~/.claude/skills/
```

Then in Claude Code, the skill auto-triggers when you ask about World Cup predictions.

## Disclaimer

All predictions are for **entertainment and discussion only**. Sports are inherently unpredictable — even 90% confidence predictions can be wrong. Not betting advice.

## License

MIT
