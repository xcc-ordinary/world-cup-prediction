# 数据源参考

## 一、历史世界杯数据

### 维基百科（首选）

**历年世界杯主页：**
- 通用入口：`https://en.wikipedia.org/wiki/FIFA_World_Cup`
- 2018：`https://en.wikipedia.org/wiki/2018_FIFA_World_Cup`
- 2022：`https://en.wikipedia.org/wiki/2022_FIFA_World_Cup`
- 2026：`https://en.wikipedia.org/wiki/2026_FIFA_World_Cup`

**关键子页面（URL 模式）：**
- 小组赛：`/wiki/<YEAR>_FIFA_World_Cup_Group_<LETTER>`
- 淘汰赛：`/wiki/<YEAR>_FIFA_World_Cup_knockout_stage`
- 预选赛：`/wiki/<YEAR>_FIFA_World_Cup_qualification`
- 球队统计：`/wiki/<COUNTRY>_at_the_FIFA_World_Cup`

**中文维基（备选，URL 模式）：**
- `https://zh.wikipedia.org/wiki/<YEAR>年国际足联世界杯`

### RSSSF（最完整、机器友好度中等）

- 主页：`https://www.rsssf.org/tablesw/worldcup.html`
- 历年比赛数据：`https://www.rsssf.org/tables/20<YY>full.html`
- 含所有国际 A 级赛事交锋记录

### FIFA 官网

- 世界杯主页：`https://www.fifa.com/en/tournaments/mens/worldcup`
- 排名（非世界杯年，排名页面独立）：`https://www.fifa.com/en/fifa-world-ranking`
- 2026 预选赛：FIFA 官网 > Tournaments > World Cup > Qualifiers

---

## 二、实时/近期数据

### 球队实力评估

| 来源 | URL | 说明 |
|------|-----|------|
| **ELO 评分** | `https://eloratings.net/` | 比 FIFA 排名更精确，每日更新 |
| **FIFA 排名** | `https://www.fifa.com/en/fifa-world-ranking` | 官方排名，每月更新 |
| **Football Database** | `https://footballdatabase.com/` | 含俱乐部+国家队综合评分 |

### 博彩赔率（市场隐含概率参考）

| 来源 | URL | 说明 |
|------|-----|------|
| **OddsPortal** | `https://www.oddsportal.com/football/world/world-cup/` | 聚合多家博彩公司赔率 |
| **Bet365** | `https://www.bet365.com/` | 需注意地域限制 |
| **William Hill** | `https://sports.williamhill.com/` | 老牌博彩 |

### 球队新闻/伤病

| 来源 | URL | 说明 |
|------|-----|------|
| **Transfermarkt** | `https://www.transfermarkt.com/` | 球员身价+伤病信息 |
| **ESPN FC** | `https://www.espn.com/soccer/` | 新闻+数据 |
| **Sky Sports** | `https://www.skysports.com/football` | 英文新闻 |

### 交锋记录

| 来源 | URL | 说明 |
|------|-----|------|
| **11v11** | `https://www.11v11.com/teams/<team>/tab/opposingTeams/` | 完整的国家队交锋历史 |
| **worldfootball.net** | `https://www.worldfootball.net/` | 含具体比赛数据 |

---

## 三、数据抓取策略

### 优先级顺序

1. **WebFetch** → 直接抓维基百科页面（免费、稳定、结构好）
2. **BeautifulSoup 脚本** → 当表格需要解析时，写临时 Python 脚本
3. **ELO 评分 API** → eloratings.net 数据可直接解析
4. **备选爬取** → 如主源不可用，切换到 RSSSF / 中文维基

### 抓取原则

- 所有数据必须标注来源 URL 和获取时间
- 抓取失败时，尝试备选源而非放弃
- 赔率数据只在需要"市场参考"时抓（非必须）
- 历史回测只用赛前的历史数据，不使用赛后数据反推

### 反爬与限制

- 维基百科无严格反爬（REST API 友好）
- 博彩网站可能有地域限制和反爬
- 不要高频请求导致 IP 被封
- 尊重 robots.txt
