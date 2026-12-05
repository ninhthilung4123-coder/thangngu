# C1: Solana-native mid/small-cap tokens on Binance spot (supply and project health, as of 2026-12-05)

Research conditions, to read first:
- WebFetch could not reach coinmarketcap.com, www.coingecko.com, cryptorank.io, defillama.com, www.binance.com, dev.to, mitrade.com or solanacompass.com in this session. These hosts must be allowed in the session's network settings before anyone can verify the numbers directly. github.com could be fetched.
- So most numbers below come from search-engine snippets of those pages, or from secondary news. They were not read on the primary page. Treat every market-cap number as **indicative**. Each one carries its own date.
- I found no single page that lists all Solana tokens on Binance spot. Listing status is confirmed token by token where I found evidence, and the rest are marked as unverified.

## Q1. Which Solana-native tokens trade spot on Binance, and are any delisted?

### Takeaway
None of the candidates turned up in a 2026 Binance spot delisting batch. Evidence of a Binance spot listing was found for KMNO, PUMP and HNT (HNT added only in July 2026). WIF and ACT carry Binance's Monitoring Tag, which is a delisting-risk warning. DRIFT has no evidence of a Binance spot listing and should be excluded. For JUP, RAY, PYTH, JTO, W, BONK, ORCA, TNSR, RENDER, ME, BOME, PNUT, PENGU and TRUMP, I did not re-verify the listing this session. They are absent from every 2026 delisting batch found.

### Cited Findings
- 2026 Binance delisting batches found: May 27 (ATA, FARM, MLN, PHB, SYS), July 10 (ALCX, ARDR, NFP, POND), Aug 17 (ACX, Hashflow, PIVX, PYR, VANRY, VIC). None of these is a Solana-ecosystem candidate. — [DEXTools](https://www.dextools.io/news/binance-delist-5-tokens-ata-mln-phb-sys-farm-may-2026); [crypto.news](https://crypto.news/binance-to-delist-6-tokens-on-aug-17/)
- A Binance notice removes **pairs** BMT/FDUSD, GMT/BTC, **ME/BTC** and TOWNS/FDUSD on "November 28". The year is not stated in the snippet, and removing a pair is not delisting the token. — [bitcoinworld (aggregator)](https://bitcoinworld.co.in/binance-delist-spot-trading-pairs-3/)
- **WIF (dogwifhat)** received Binance's **Monitoring Tag** on 6 Mar 2026, in a batch with COS, DEGO, FORTH, FUN, HOOK, LRC, MBOX and OXT. Binance says tagged tokens have "notably higher volatility and risks" and are reviewed periodically. — [CoinStats](https://coinstats.app/en/news/3d3afad50a9134af437fbc2fcbed138f872ddb370227292643ba6bfa5c892a7a_Binance-Adds-Monitoring-Tag-to-Dogwifhat-and-Eight-Other-Tokens/); [coinalertnews](https://coinalertnews.com/news/2026/03/06/binance-monitoring-tag-changes-2026)
- **ACT** (Act I, a Solana AI meme) received the Monitoring Tag on 18 Jun 2026. — [CryptoBriefing](https://cryptobriefing.com/binance-monitoring-tag-act-blur-pivx-qkc/)
- Most recent Monitoring Tag batch found: 20 Nov 2026 (BANK, INIT, MITO, ONE, THE, ZIL). No Solana candidates are in it. — [CoinStats/BeInCrypto via search](https://beincrypto.com/binance-monitoring-tag-seven-tokens-delisting/)
- **KMNO**: "Binance Will List Maple Finance (SYRUP) and Kamino Finance (KMNO) with Seed Tag Applied", 6 May 2025. — [Binance](https://www.binance.com/en/support/articles/2ebd8f9d2acc4123a9f372a650760b66); [BeInCrypto](https://beincrypto.com/binance-listing-maple-kamino-rallies)
- **PUMP** (pump.fun) went live on Binance spot on 11 Sep 2025 with PUMP/USDT and PUMP/TRY pairs and a Seed Tag. — [Coinspeaker](https://www.coinspeaker.com/binance-to-list-pump-fun-pump-price-reacts/); [chainplay](https://chainplay.gg/blog/pump-token-listing-celebration-and-event-details-on-binance-spot/)
- **HNT**: Binance reportedly "added HNT to its spot trading lineup" in about July 2026. This comes from NewsBTC republished by Mitrade. I found no official Binance announcement. — [Mitrade/NewsBTC (9 Jul 2026)](https://www.mitrade.com/insights/news/live-news/article-3-1888030-20260709)
- **DRIFT**: no search result shows a Binance spot listing. — (absence of evidence; search "Binance spot listing Kamino KMNO Drift DRIFT Helium HNT", 2026-12-05)

### Inferences
- Treat WIF and ACT as "at risk": Monitoring-tagged tokens have later been delisted (FARM, MLN and SYS were tagged on 14 Apr and delisted on 27 May 2026).
- KMNO and PUMP were listed with a Seed Tag. I found no evidence of whether the tag has since been removed.
- Size: the largest Solana-ecosystem token after SOL and the LSTs is PUMP at about $1.19B (Coinranking, ~29 Oct 2026). JUP was about $752M. Every candidate is therefore far below a typical top-30 threshold of several billion dollars. The exact top-30 cutoff was not verified. — [Coinranking](https://coinranking.com/ecosystems/solana)

### Gaps
- No official Binance listing page could be fetched (binance.com is blocked). Spot status of JUP, RAY, PYTH, JTO, W, BONK, ORCA, TNSR, RENDER, ME, BOME, PNUT, PENGU and TRUMP was not re-verified this session, beyond their absence from delisting batches.
- Other Solana tokens likely on Binance were not researched: IO (io.net), LAYER (Solayer), GMT, FIDA, HUMA, MET (Meteora), 2Z (DoubleZero), DOOD, ACT, and possibly others.
- Whether the "Nov 28" ME/BTC pair removal is 2025 or 2026. Either way the ME token stays listed on other pairs.

## Q2. Host-chain post-quantum status, inherited by all these tokens

### Takeaway
Every SPL token on Solana inherits Solana's Ed25519 signatures. There is no protocol-level PQ protection. The only live option is the **opt-in, app-level Winternitz vault**. Falcon is implemented in the Anza and Firedancer code but is not activated. None of the tokens below has a token-specific PQ feature that I found.

### Cited Findings
- Solana Foundation (27 Apr 2026): Anza and Firedancer each implemented an initial **Falcon** in their repos. The plan has three phases, and "no immediate protocol changes" are planned. — [Solana Foundation](https://solana.com/news/quantum-readiness)
- Blueshift's Winternitz Vault is an optional app-level add-on, live for 2+ years. — [Solana Foundation](https://solana.com/news/quantum-readiness)
- solana-winternitz v0.1.0/0.1.1 lacked the Winternitz checksum. The fix in 0.2.0/0.3.0 (14 Nov 2026) is unaudited and incompatible with 0.1.x. — [Solana Compass](https://solanacompass.com/news/winternitz-shield-solana-foundation-researcher-releases-tool-for-the-missing-checksum-in-solana-winternitz-v01) (from the earlier SOL note, research_notes/Layer 1 Binance chống lượng tử/nhom_a_von_hoa_lon.md)

### Inferences
- On criterion (1), all tokens below score the same as SOL: "opt-in app vault only; protocol still ECC". W is also bridged to EVM chains, so it carries those chains' ECC exposure too.

### Gaps
- I found no Solana token on this list that advertises its own PQ feature. No dedicated search was run per token, so this is "not found", not "confirmed absent".

## Q3. Token profiles: supply (criterion 2), activity and health (criterion 3), market cap and FDV

### Takeaway
Hard caps are common: W and PYTH at 10B, ORCA at 100M, WIF fixed at about 999M, and JUP at about 7B after burns. Most of these also have revenue-funded buybacks. Market caps fell sharply through 2026. Revenue at most protocols in Q2–Q3 2026 is a fraction of 2025 levels (Raydium, Bonk, Helium, Jito). Public GitHub activity is strong for JUP, PYTH, JTO, W, KMNO and RAY, moderate for ORCA, HNT and RENDER, and stale for TNSR and ME.

### Cited Findings

**JUP (Jupiter): DEX aggregator / DeFi superapp**
- Supply: about 3.3B circulating (DefiLlama 3.319B; The Block 3.3B of 6.9B total). Original max was 10B. A 2025 burn of 3B brought the total to about 7B. — [DefiLlama unlocks](https://defillama.com/unlocks/jupiter); [The Block](https://www.theblock.co/price/jupiter); [KuCoin insight](https://www.kucoin.com/news/insight/JUP/6a6e921e9bd7940008578541); [CMC Academy (3B burn)](https://coinmarketcap.com/academy/article/jupiters-token-price-rises-40percent-after-announcing-3-billion-token-burn-and-50percent-fee-buyback-plan)
- Unlocks: team vesting reportedly ended in Jan 2026, and emissions were voted to "net zero" in Feb 2026. — [KuCoin](https://www.kucoin.com/news/insight/JUP/6a6e921e9bd7940008578541). DefiLlama shows no upcoming unlocks (as of 2 Dec 2026), with about 427.78M team tokens in custody and no schedule. — [DefiLlama](https://defillama.com/unlocks/jupiter). **Conflict:** MEXC lists about 53.47M/month unlocks plus a 200M unlock on 31 Jan 2027. — [MEXC](https://www.mexc.com/tr-CT/price/JUP/tokenomics)
- Burn/buyback: in Nov 2025 the DAO voted about 86% to burn the Litterbox Trust (reported as 121M–130M JUP). Jupiter docs say about 134M burned. — [Jupiter forum](https://discuss.jup.ag/t/new-dao-vote-proposal-to-burn-the-litterbox/39627); [Gate](https://www.gate.com/blog/14831); [Jupiter docs](https://docs.jup.ag/user-docs/more/jup-token/transparency). About 50% of protocol revenue goes to buybacks (Litterbox). RootData shows Nov 2026 income of $3.82M and buybacks of $3.36M. These figures are likely partial and the page is marked as updated 30 Oct. — [RootData](https://www.rootdata.com/Projects/detail/Jupiter?k=MTAwMDA%3D)
- Market cap: $752.59M, FDV $2.27B (MarketCapOf, 24 Nov 2026). Also $801.6M MC / $1.657B FDV (CoinGecko-based, 3 Nov 2026). The FDV figures conflict, probably 10B vs about 7B supply bases. — [MarketCapOf](https://marketcapof.com/crypto/jupiter-exchange-solana/); [Bybit (MC $798.25M, 8 Nov)](https://www.bybit.com/en/price/jupiter-exchange-solana/)
- Activity: the jup-ag GitHub org has 206 repos. The most recently updated are docs (4 Dec 2026), raydium-clmm fork (3 Dec), jupusd-program (1 Dec) and jupiter-plasma (30 Nov). — [GitHub jup-ag](https://github.com/jup-ag)
- Sentiment: Blockworks said buybacks were too small relative to FDV. A forum post titled "Facing the Facts: Jupiter's Real Problems…" criticises the team. — [Blockworks](https://blockworks.com/news/jupiter-tokens-fate); [Jupiter forum](https://discuss.jup.ag/t/facing-the-facts-jupiter-s-real-problems-and-misleading-narratives-put-forth-by-the-team/37547?hl=en-GB)

**RAY (Raydium): AMM/DEX + LaunchLab + tokenized stocks**
- Supply: 272.34M circulating (Blockworks Q3 2026). CoinCub gives 269.86M. The buyback wallet holds 87.52M RAY, or 32.1% of circulating. The tokens are **parked, not burned**. — [Blockworks Q3 via KuCoin](https://www.kucoin.com/blog/raydium-q3-2026-revenue-ray-buybacks-tokenized-stocks); [Coincub](https://coincub.com/price-prediction/raydium-ray-price-prediction/); [memeburn critique](https://memeburn.com/raydium-ray-buyback-protocol-revenue-analysis/)
- Revenue/buyback: 12% of trading fees go to RAY buybacks. Q3 2026 net revenue was $7.99M (+264% QoQ), with $5.23M of buybacks. That is still 72.1% below Q3 2025 ($28.62M). Q1 2026 net revenue was $5.79M. Cumulative buybacks: $190.4M (Jul 2025), about $199.1M by Q2 2026. — [Solana Compass / Blockworks](https://solanacompass.com/news/raydium-q3-2026-net-revenue-jumps-264-to-799m-on-tokenized-stocks-and-launchlab-blockworks-report-shows); [The Block](https://www.theblock.co/news/defi/2025-07-17-solana-dex-raydiums-cumulative-token-buybacks-surpass-190-million-363090)
- Market cap: about $366.5M at about $1.36 (Bybit, 27 Nov 2026). — [Bybit](https://www.bybit.com/en/price/raydium/)
- Activity: raydium-io/raydium-clmm last commit on 27 Oct 2026 ("rename create_permissioned_pool to create_customizable_pool_v2…", #204). — [GitHub](https://github.com/raydium-io/raydium-clmm/commits/master)

**PYTH (Pyth Network): oracle**
- Supply: max 10B. 2.13B PYTH (about 21% of total) unlocked on 19–20 May 2026. — [TradingView/CoinMarketCal](https://www.tradingview.com/news/coinmarketcal:38e8d6ed1094b:0-pyth-network-pyth-2-13b-token-unlock-19-may-2026); [BeInCrypto](https://beincrypto.com/token-unlocks-third-week-of-may-2026/)
- Buyback: the "PYTH Reserve" was launched in Dec 2025, using 33% of the DAO treasury for monthly PYTH purchases. The first buyback was about $100k–200k. — [The Block](https://www.theblock.co/news/business/2025-12-12-pyth-token-buyback-program-33-dao-treasury-monthly-pyth-purchases-382357); [Pyth blog](https://www.pyth.network/blog/introducing-the-pyth-reserve-turning-institutional-adoption-into-sustainable-network-value). There is a monthly purchase report for May 2026. — [Pyth forum](https://forum.pyth.network/t/may-2026-pyth-purchases-report/2600). A forum post titled "Product-Market Fit Achieved, Token-Market Fit Unresolved" captures the sentiment. — [Pyth forum](https://forum.pyth.network/t/pyth-product-market-fit-achieved-token-market-fit-unresolved/2468)
- Market cap: about $470.6M at about $0.047 (ripr.trade, 25 Nov 2026). Earlier: MC $395.2M / FDV $501.9M (Sep 2026). **Flag:** $0.047 × 10B = $470M, so the Nov "MC" may actually be FDV. — [ripr.trade](https://ripr.trade/coins/pyth/HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3); [search snippet, Sep 2026 article](https://www.mexc.com/it-IT/news/976077)
- Activity: pyth-network/pyth-crosschain last commit on 2 Dec 2026 ("feat(lazer/contracts): accept the updateMarketSession…", #4107). — [GitHub](https://github.com/pyth-network/pyth-crosschain/commits/main)

**JTO (Jito): MEV/liquid staking infra + JTX trading**
- Unlocks: "final stages of the vesting schedule". There was a $5.02M unlock in the week of 8 Sep 2026 (CMC AI). A June 2026 analysis counted about 37M JTO per 90 days of linear vesting. — [CMC AI](https://coinmarketcap.com/cmc-ai/jito/price-prediction/); [DEV/MrNasdog](https://dev.to/mrnasdog/jto-inflation-analysis-june-2026-vesting-with-nothing-to-absorb-it-ea1)
- Buyback: JIP-38 passed on 13 Jul 2026. The DAO's 80% share of JTX fees goes to JTO buy-and-burn until a Q4 2027 review. JTX launched on 14 Jul 2026. DefiLlama has no JTX fee adapter, so the buyback size cannot be verified. — [CryptoBriefing](https://cryptobriefing.com/jito-jip-38-jtx-trade-buybacks/); [Mitrade](https://www.mitrade.com/insights/news/live-news/article-3-1901424-20260715)
- Revenue: Q2 2026 protocol revenue was about $1.28M, down 45% QoQ (Blockworks). — [Blockworks Q2 2026](https://blockworks.com/api/investor-report/jito-token-holder-report-q2-2026/pdf)
- Market cap: $151.4M MC, $336.1M FDV (**Mar 2026, stale**). No Nov/Dec figure found. — [search snippet via CMC AI](https://coinmarketcap.com/cmc-ai/jito/price-prediction/)
- Activity: jito-foundation/jito-solana last commit on 4 Dec 2026 ("ci: Build the CI image locally", #1822). — [GitHub](https://github.com/jito-foundation/jito-solana/commits/master)

**W (Wormhole): cross-chain messaging. Multichain token, native on Solana and EVM**
- Supply: cap 10B, "no inflation". About 6.80B circulating (DefiLlama, CMC). Tokenomist says 6.10B and tokenomics.com 6.17B (Jul 2026), so the trackers conflict. The most recent cliff was 50.41M W on 27 Nov 2026. The schedule runs to May–Oct 2028. — [DefiLlama](https://defillama.com/unlocks/wormhole); [Tokenomist](https://www.tokenomist.ai/wormhole/tokenomics); [The Block](https://www.theblock.co/news/ecosystems/2025-09-17-wormhole-rolls-out-strategic-w-token-reserve-funded-by-onchain-and-off-chain-protocol-revenue-371103)
- Value accrual: W 2.0 (Sep 2025) added the Wormhole Reserve, funded by on- and off-chain revenue, plus a 4% target base yield. — [Wormhole blog](https://wormhole.com/blog/wormhole-announces-w-token-2-0-upgrade)
- Price: about $0.0104 (CryptoTicker citing CMC, 9 Nov 2026). This implies MC ≈ $70M, which I could not verify; treat as suspect. — [CryptoTicker](https://cryptoticker.io/en/prediction/wormhole-price-prediction/)
- Activity: wormhole-foundation/wormhole last commit on 1 Dec 2026 (CodeQL rules, #5116). — [GitHub](https://github.com/wormhole-foundation/wormhole/commits/main)

**ORCA (Orca): concentrated-liquidity DEX**
- Supply: **100M hard cap**, in the "final stretch of emissions" (title of a 2026 analysis). — [DEV/MrNasdog](https://dev.to/mrnasdog/orca-orca-solana-dex-with-a-100m-hard-cap-final-stretch-of-emissions-100g)
- Buyback: the share of protocol revenue going to xORCA buybacks rose from 20% to **40%** in Jan 2026. xORCA buybacks were $685.86K in Q3 2026 (DefiLlama). For Q4 2026 to date, DefiLlama shows $462.72K and TechFlow about $91K, which conflict. A further 10%-of-fees team buyback proposal is unconfirmed. — [DefiLlama](https://defillama.com/token/orca); [KuCoin](https://www.kucoin.com/blog/id-orca-price-surge-buyback-proposal-governance-vote); [TechFlow](https://techflowpost.com/en-US/article/34391)
- Revenue: TVL about $256.66M, annualized fees about $70.57M, annualized revenue about $8.49M (2 Sep 2026). ORCA rose 80%+ in early Oct 2026. — [KuCoin](https://www.kucoin.com/blog/id-orca-price-surge-buyback-proposal-governance-vote)
- Activity: orca-so/whirlpools last commit on 12 Oct 2026 ("add 2026-01-14 audit reports", #1414). That is 54 days ago, inside the 90-day window. — [GitHub](https://github.com/orca-so/whirlpools/commits/main)
- Market cap: not found for Nov/Dec 2026.

**KMNO (Kamino): lending**
- Supply: the next unlock was 226.05M KMNO on 30 Nov 2026 (2.26% of supply, implying a 10B total). The schedule runs from 29 Apr 2024 to 30 Mar 2027. — [CoinGlass](https://www.coinglass.com/currencies/KMNO/vesting); [tokenomics.com](https://app.tokenomics.com/tokenomics/kamino/unlocks)
- Value accrual: **none**. "KMNO is not a claim on Foundation revenue, distributions or equity." In the 30 days to 3 Nov 2026: fees $5M, protocol revenue $607,996, holder revenue $0. — [CryptoSlate](https://cryptoslate.com/kamino-ties-most-of-weiszs-kmno-allocation-to-valuation-but-holders-have-no-foundation-revenue-claim/)
- Activity: Kamino-Finance/klend released 1.28.1 on 2 Dec 2026. TVL about $1.302B (DefiLlama snippet, undated). — [GitHub](https://github.com/Kamino-Finance/klend/commits/master); [DefiLlama](https://defillama.com/protocol/kamino)

**TNSR (Tensor): NFT marketplace + Vector trading app**
- Supply: next unlock 14.82M TNSR on 30 Nov 2026 (1.48% of supply, implying 1B total), worth about $270.5K. — [CoinGlass](https://www.coinglass.com/currencies/TNSR/vesting)
- Value accrual: after the Tensor Foundation acquired the marketplace (21 Nov 2025), 100% of marketplace fees go to the TNSR treasury. Vector's 50% revenue share is an older report. — [Blockworks filing](https://blockworks.com/token-transparency/filing/tensor); [Blockworks](https://blockworks.co/news/tensor-memecoin-app-revenue-distribution)
- Activity: **red flag**. The most recently updated public repo in the tensor-foundation org is `escrow`, on 27 Nov 2025, over a year ago. — [GitHub tensor-foundation](https://github.com/tensor-foundation)
- Market cap: implied about $18M (270.5K ÷ 1.48%); not directly sourced.

**RENDER (Render Network): GPU rendering/AI compute (migrated from Ethereum)**
- Supply: it mints about 5.9M RENDER/yr, and burns offset only about 25% of that in the year to 19 Nov 2026, so supply is net inflationary. Circulating supply conflicts: CoinPaprika about 517.7M, CoinGecko 556.4M, and about 487.2M minted on Solana (20 Nov 2026). The difference comes from the open-ended RNDR→RENDER migration. — [CoinPaprika guide](https://coinpaprika.com/education/render-network); [Render BME docs](https://know.rendernetwork.com/basics/burn-mint-equilibrium)
- Price: $1.37 (20 Nov 2026). — [CoinPaprika](https://coinpaprika.com/education/render-network)
- Activity: the rendernetwork GitHub org shows c4d-plugin updated 26 Nov 2026 and RNPs (proposals) 24 Nov 2026. Core network code is not public. — [GitHub](https://github.com/rendernetwork)

**HNT (Helium): DePIN wireless**
- Supply: max 223M per Helium/CMC. The last halving was Aug 2025, to 7.5M HNT/yr. **Conflict:** CoinPaprika and Messari say HIP-149 (2026) authorised about 141M extra HNT over 36 months, raising the effective max to about 347M. Circulating: 186.3M (Altfins, 1 Sep 2026), 204.81M (DefiLlama, 29 Nov 2026), 203.26M (CoinPaprika, 20 Nov 2026). — [Helium](https://helium.com/./hnt); [docs](https://docs.helium.com/tokens); [CoinPaprika](https://coinpaprika.com/education/helium-hnt); [Messari](https://messari.io/report/helium-no-longer-inert); [DefiLlama](https://defillama.com/unlocks/helium-network)
- Buyback: **halted** in Jan 2026. The CEO redirected capital to growth; previously 100% of Helium Mobile subscriber revenue had bought HNT. — [OurCryptoTalk](https://ourcryptotalk.com/news/helium-stops-hnt-buybacks-focuses-on-network-growth); [Blockworks Q4 2025](https://cms.blockworks.co/wp-content/uploads/2026/02/Blockworks-Advisory-Helium-Token-Holder-Report-Q42025.pdf)
- Revenue: Q2 2026 DC-burn revenue was $3.35M (−14% QoQ). Q3 2026 Data Credits **fell 79% to $718K**. Helium Mobile (the carrier) was sold to Noble Mobile. — [Blockworks Q2 2026](https://blockworks.com/api/investor-report/helium-token-holder-report-q2-2026/pdf); [Solana Compass Q3](https://solanacompass.com/news/helium-q3-2026-tokenholder-report-data-credits-fall-to-718k-as-venue-wi-fi-lifts-access-points-33-and-hnt-issuance-hits-1358m); [CoinPaprika](https://coinpaprika.com/education/helium-hnt)
- Activity: helium/helium-program-library last merge on 10 Nov 2026 (#1384). — [GitHub](https://github.com/helium/helium-program-library/commits/master)

**ME (Magic Eden): NFT/multichain marketplace pivoting to "gamified entertainment"**
- Value accrual: from 1 Feb 2026, 15% of total platform revenue goes to ME, split equally between buybacks and USDC to stakers. KuCoin estimates about $20k/month of buybacks, which is small relative to FDV. — [The Defiant](https://thedefiant.io/magic-eden-token-buybacks-staking-rewards); [KuCoin](https://www.kucoin.com/news/articles/magic-eden-to-launch-me-token-buybacks-analyzing-ecosystem-impact-and-yield-mechanisms); [KuCoin flash (pivot)](https://www.kucoin.com/news/flash/magic-eden-shifts-focus-to-gamified-crypto-entertainment-platform)
- Activity: **flag**. The most recently updated public repo in me-foundation is entertainment-evm, on 21 Jun 2026 (167 days ago). — [GitHub me-foundation](https://github.com/me-foundation)
- Supply and market cap: not found this session.

**PUMP (pump.fun): memecoin launchpad (product with revenue; token used for buybacks)**
- Supply: about 1T total (the 82.5B unlock on 12 Jul 2026 = 8.25%). In late Apr 2026 it burned about $370M of bought-back PUMP (about 36% of circulating). — [The Block](https://www.theblock.co/news/ecosystems/2026-04-28-pump-fun-burns-370-million-pump-399288); [CoinDesk](https://www.coindesk.com/markets/2026/04/29/pump-fun-burns-36-of-pump-supply-in-usd370-million-wipe-locks-50-revenue-into-ongoing-buybacks); [DEXTools](https://www.dextools.io/news/pump-fun-july-12-unlock-buyback-onchain-data-2026)
- Buyback: switched from 100% of revenue to **50% of net revenue** buy-and-burn for one year (from Apr 2026). 30-day revenue was $28.4M (DefiLlama via KuCoin, date unclear). — [CoinDesk](https://www.coindesk.com/markets/2026/04/29/pump-fun-burns-36-of-pump-supply-in-usd370-million-wipe-locks-50-revenue-into-ongoing-buybacks); [KuCoin](https://www.kucoin.com/news/flash/pump-faces-1-25m-unlock-pressure-amid-shrinking-buybacks)
- Market cap: about $1.19B (Coinranking, ~29 Oct 2026). — [Coinranking](https://coinranking.com/ecosystems/solana)

**BONK: meme coin with products (BONKbot, BONK.fun, BONKplay)**
- Supply: about 87.99T circulating, max about 88.87T (CMC via SQ Magazine). Cumulative burns are about 12T, or about 12% of genesis (Blockworks Q1 2026). **Conflict:** OKX claims 65% burned. — [Blockworks Q1 2026](https://blockworks.com/api/investor-report/bonk-token-holder-report-q1-2026/pdf); [SQ Magazine](https://sqmagazine.co.uk/bonk-coin-statistics.md); [OKX](https://www.okx.com/en-us/learn/bonk-fees-buyback-solana-ecosystem)
- Revenue: ecosystem revenue was $10.44M in Q1 2026, $2.40M in Q2 (−77%) and $1.91M in Q3 (72% from BONKbot). Buyback capacity fell to about $0.25M in Q3. — [Blockworks Q2](https://blockworks.com/api/investor-report/bonk-token-holder-report-q2-2026/pdf); [Blockworks Q3](https://blockworks.com/api/investor-report/bonk-token-holder-report-q3-2026/pdf)
- Market cap: about $177M at about $0.00000202 (Cryptopolitan, undated). The same page cites $0.0000098–0.0000102 in early December, so the figures are **inconsistent**. — [Cryptopolitan](https://www.cryptopolitan.com/bonk-price-prediction/)

**Pure meme coins (no product): WIF, BOME, PNUT, PENGU, TRUMP, ACT**
- WIF: fixed supply of 998,926,392, 100% circulating since launch, mint authority revoked (as of 2 Sep 2026). Carries the Binance Monitoring Tag since 6 Mar 2026. — [Blockworks filing](https://blockworks.com/token-transparency/filing/dogwifhat)
- BOME: about 68.9B supply. A hashex auto-audit contradicts itself on mintability, so this is unverified. MC about $38.9M (undated). — [hashex](https://hashex.org/auto-audits/solana/ukHH6c7mMyiWCf1b9pnWe25TSpkDDt3H5pQZgZ74J82); [search snippet, CoinGecko meme category](https://www.coingecko.com/en/categories/113)
- PNUT: MC about $39.1M (undated). Supply not verified. — [search snippet, CoinGecko meme category](https://www.coingecko.com/en/categories/113)
- PENGU: MC about $278M, FDV about $393M (26 Nov 2026), so about 71% is circulating. Tied to the Pudgy Penguins brand. — [search snippet, coingabbar](https://www.coingabbar.com/en/best-meme-coins-to-watch-december-2026)
- TRUMP: the market cap sources conflict: $164M vs about $460–490M (Nov 2026). — [search snippet, coingabbar](https://www.coingabbar.com/en/best-meme-coins-to-watch-december-2026)

### Inferences
- Rough % circulating, from the figures above: WIF 100%; PYTH about 79% (Sep MC/FDV ratio); PENGU about 71%; W about 68%; JUP about 47% of 7B but with emissions paused; JTO about 45% (Mar 2026, now higher); RENDER and HNT are not capped in practice (net mint).
- Revenue collapse across 2026 is the common pattern: Raydium Q3 revenue is −72% YoY, Bonk −82% Q1→Q3, Helium DC −79% QoQ in Q3, Jito −45% QoQ in Q2. Buybacks scale down with revenue.
- Raydium's buyback wallet is not burned, so the 32% of circulating it holds could in principle return to market.

### Gaps
- Nov/Dec 2026 market cap or FDV for ORCA, JTO, KMNO, TNSR, RENDER, HNT, ME, W (only a suspect price), BOME and PNUT. The aggregators were blocked.
- RAY max supply, RENDER max supply, ME supply and unlocks, PNUT supply, and BOME mint authority are unverified.
- Whether Orca's extra 10% buyback proposal and the Jupiter 50%→70% buyback proposal passed.
- PUMP and BONK GitHub activity was not checked.

## Q4. Which tokens best combine hard cap, mostly unlocked supply, real revenue or buyback, and active development?

### Takeaway
On the evidence gathered, the strongest combinations are **PYTH**, **ORCA**, **RAY** and **JUP**, with **W** and **JTO** next. HNT, RENDER, KMNO, TNSR and ME each fail at least one criterion clearly. The memes (WIF, BOME, PNUT, PENGU, TRUMP, ACT) have no product. WIF is the cleanest on supply but carries a Monitoring Tag. All inherit Solana's weak PQ status.

### Cited Findings
- PYTH: 10B cap; ~79% circulating after the May 2026 unlock; PYTH Reserve buyback; commit on 2 Dec 2026. — sources in Q3 (PYTH)
- ORCA: 100M hard cap, emissions nearly done; 40% of revenue to xORCA buybacks; commit on 12 Oct 2026. — sources in Q3 (ORCA)
- RAY: 12% of fees to buybacks; Q3 2026 revenue $7.99M; commit on 27 Oct 2026. Buybacks are parked, not burned, and the max supply is unverified. — sources in Q3 (RAY)
- JUP: total about 7B after burns; emissions "net zero"; about 50% of revenue to buybacks; most active GitHub org; but only ~47% circulating and FDV conflicts. — sources in Q3 (JUP)

### Inferences
Ranking of non-meme tokens (fact-based, not investment advice):
1. **PYTH** best fits "hard cap + mostly unlocked + buyback + very active". Caveat: the buyback is small relative to unlocks, and one more 2.13B unlock is likely in May 2027 (inferred from the 21%-per-year schedule; not directly sourced).
2. **ORCA**: the hard cap is the smallest and cleanest. Revenue is modest (~$8.5M annualized) and Q4 buyback data conflicts.
3. **RAY**: the biggest cumulative buyback in the group, but revenue is down sharply YoY and the bought-back tokens are not burned.
4. **JUP**: strong product and development, but supply is about half locked and team or DAO allocations could return.
5. **W** (capped, reserve, active, but heavy price decline and ~32% still to unlock through 2028) and **JTO** (vesting ending, buyback now active but small and unverifiable).
- Excluded or weak:
  - **HNT**: cap possibly raised by HIP-149, buybacks stopped, revenue −79%.
  - **RENDER**: net inflation.
  - **KMNO**: zero holder value accrual, unlocks until Mar 2027.
  - **TNSR**: public GitHub stale for over a year.
  - **ME**: public GitHub stale for 167 days, small buyback.
  - **DRIFT**: not on Binance spot.

### Gaps
- Without live aggregator access, the % circulating and FDV comparisons above use figures of mixed dates (Mar–Nov 2026). Re-check them on CoinMarketCap, CoinGecko or Tokenomist once those hosts are allowed.
- No reliable December 2026 community-sentiment data per token was found beyond the forum critiques cited.
