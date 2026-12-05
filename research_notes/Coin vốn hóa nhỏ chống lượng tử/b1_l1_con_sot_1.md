# B1: L1 / native-chain coins missing from earlier lists, batch 1 (HYPE, RUNE, IOTX, CHZ, RON, AXL, OSMO, NTRN, DYM, SAGA, INIT, MOVE, BB, OM, G), as of 2026-12-05

Method notes, read these first:
- These hosts were blocked in this session (DNS failure): coinmarketcap.com, cryptorank.io, coinstats.app, onekey.so, blockchainreporter.net, iotex.io, blog.iotex.io, community.iotex.io. api.coingecko.com and api.binance.com were blocked as stated in the brief. Most supply and market numbers below therefore come from search-result snippets of aggregator pages, not pages I fetched myself. Treat them as secondary.
- GitHub commit dates come from fetching github.com/.../commits pages (and gitlab.com for THORChain) on 2026-12-05. I did not use the gh CLI or the GitHub API.
- "No PQ signal found" means one or two targeted searches found nothing. It is not proof that nothing exists.

## Q1. Eligibility screen: trading spot on Binance today, and a real own chain?

### Takeaway
Two coins are dropped: **RON**, because Ronin became an Ethereum L2 in May 2026, and **NTRN**, because Binance delisted it from spot on 1 Apr 2026. The other 13 pass provisionally. Two carry Binance risk labels: **INIT** has had a Monitoring Tag since 20 Nov 2026, and **HYPE** was listed 24 Sep 2026 with a Seed Tag, which was reportedly removed on 20 Nov 2026. For RUNE, IOTX, DYM, BB, G, OSMO, MOVE and MANTRA (formerly OM), "still listed" rests on finding no delisting notice. I could not open Binance's live spot list.

### Cited Findings
**Dropped**
- **RON (Ronin): DROP, no longer its own chain.** Ronin completed its migration to an Ethereum L2 on the OP Stack, with EigenDA for data availability, on 12–13 May 2026. Sources disagree on the exact day. RON's annual inflation was cut about 9x and RON remains the gas token — [KuCoin News](https://www.kucoin.com/news/flash/ronin-completes-ethereum-l2-migration-and-adjusts-ron-tokenomics); [OurCryptoTalk](https://ourcryptotalk.com/news/ronin-completes-ethereum-l2-migration-op-stack); plan announced Aug 2025 — [The Block](https://www.theblock.co/post/367152/ethereum-is-back-ronin-chain-to-transition-into-layer-2-citing-network-security-scalability-and-success)
- **NTRN (Neutron): DROP, delisted from Binance spot on 1 Apr 2026.** It was in the same batch as A2Z, FORTH, HOOK, IDEX, LRC, RDNT and SXP — [CoinGape](https://coingape.com/binance-to-delist-eight-tokens-on-april-1/)

**Pass, with notes**
- **HYPE (Hyperliquid L1):** Binance spot trading opened 24 Sep 2026 at 11:00 UTC with HYPE/USDT, HYPE/USDC and HYPE/TRY, under a Seed Tag — [BeInCrypto](https://beincrypto.com/binance-lists-hyperliquid-hype-seed-tag/); [crypto.news](https://crypto.news/binance-to-list-hype-with-3-spot-pairs-on-sept-24/). Two secondary sources say the Seed Tag was removed for MORPHO and HYPE on 20 Nov 2026, but another aggregator does not name the two tokens. Conflict flagged — [CoinGabbar](https://www.coingabbar.com/en/binance-monitoring-tag-six-tokens); [AiCoin](https://www.aicoin.com/en/article/558716). Hyperliquid runs its own L1 (HyperCore plus HyperEVM) — [Galaxy Research](https://www.galaxy.com/insights/research/hyperliquids-l1-begins-to-find-its-footing)
- **RUNE (THORChain):** I found no 2025–2026 delisting notice. THORChain is its own Cosmos-SDK chain (`thornode`) — [GitLab thornode](https://gitlab.com/thorchain/thornode/-/commits/develop?format=atom). The exploit and restart in May 2026 are covered under Q4.
- **IOTX (IoTeX L1):** I found no delisting notice. IoTeX is its own L1 with an `iotex-core` node — [GitHub](https://github.com/iotexproject/iotex-core/commits/master)
- **CHZ (Chiliz Chain):** Binance removed only the CHZ/BTC *pair* in May 2026. The token itself stays listed — [OneKey blog (search snippet)](https://onekey.so/blog/ecosystem/binance-will-delist-avaxeth-chzbtc-fetbnb-and-other-spot-trading-pairs-20260519165234/). Chiliz Chain is its own EVM L1 (repo `chiliz-chain/v2`) — [GitHub org](https://github.com/chiliz-chain)
- **AXL (Axelar):** Binance removed one AXL *pair* on 5 Jun 2026. The token stays listed — [OneKey blog (search snippet)](https://onekey.so/blog/ecosystem/binance-to-delist-7-spot-trading-pairs-on-june-5-2026-impacting-axl-crv-egld-and-more-20260602170404/). Axelar is its own Cosmos chain (`axelar-core`). I could not open the page to see which pair was removed.
- **OSMO (Osmosis):** Listed in Binance's Innovation Zone on 28 Oct 2022 — [Binance](https://www.binance.com/en/support/articles/0c5d8ebc2ce1441ebb86c350a9950b65). I found no 2025–2026 delisting. A March 2026 draft proposal ("COSMOSIS") would merge Osmosis into the Cosmos Hub and convert OSMO to ATOM at 0.0355 ATOM per 1.998 OSMO. Cosmos Labs opposed it in its current form. A Binance Square post claims governance narrowly rejected it, which I could not verify — [crypto.news](https://crypto.news/osmosis-proposes-osmo-to-atom-conversion-to-deepen-cosmos-hub-ties/); [Cosmos forum](https://forum.cosmos.network/t/proposal-draft-acquisition-and-merger-of-osmosis-into-the-cosmos-hub-aka-cosmosis/16717)
- **DYM (Dymension Hub):** I found no delisting. Dymension is its own Cosmos L1 (`dymension`) — [GitHub](https://github.com/dymensionxyz/dymension/commits/main)
- **SAGA:** Binance ended only the SAGA/FDUSD pair, on 11 Sep. "Users can still buy and sell … SAGA through other supported trading pairs." The year of that notice was not confirmed — [CoinTurk](https://en.coin-turk.com/binance-to-delist-3-altcoin-pairs-with-low-volume-on-september-11/). Saga runs its own chain (SSC mainnet) plus chainlets — [Cointelegraph](https://cointelegraph.com/news/saga-pauses-sagaevm-after-7m-exploit)
- **INIT (Initia L1):** Listed via Launchpool on 24 Apr 2025 with a Seed Tag — [Binance](https://www.binance.com/en/support/articles/c288d0d677304b9e9246eceae0237ff3). **Monitoring Tag added 20 Nov 2026**, together with BANK, MITO, ONE, THE and ZIL — [CoinGabbar](https://www.coingabbar.com/en/binance-monitoring-tag-six-tokens); [TechFlow](https://techflowpost.com/en-US/newsletter/145940). One analysis found that 35 of 60 tokens tagged between 2 Jan and 9 Oct 2026 were later delisted (same coverage).
- **MOVE (Movement):** The Movement network launched in Dec 2024 as an Ethereum L2 (mainnet beta). The **M1 L1 mainnet** was announced live on 22 Dec 2025 — [press release via FinancialContent](https://markets.financialcontent.com/bpas/article/gnwcq-2025-12-22-movements-m1-mainnet-goes-live-the-peoples-chain-is-here); The Block, 2 Jun 2026: "Movement seeks new life as Layer 1" — [The Block](https://www.theblock.co/post/403264/movement-seeks-new-life-as-layer-1). Binance's price page shows MOVE as listed — [Binance](https://www.binance.com/en/price/movement). Conflict flag: a MEXC article said a $38M sell-off caused Binance and Coinbase to suspend MOVE trading. I could not confirm that or a resumption date. It is probably the 2025 market-maker ban rather than a delisting, but this is unverified.
- **BB (BounceBit):** I found no delisting. BounceBit has its own PoS chain node, `bouncebit-chain-node`, but its public repo is stale (see Q4) — [GitHub org](https://github.com/BounceBit-Labs)
- **OM → MANTRA (MANTRA Chain):** On 3 Mar 2026, at block 13,000,000 (chain v7.0.0), the ticker changed from OM to MANTRA with a 1:4 non-dilutive split, and decimals moved from 6 to 18 — [Invezz](https://invezz.com/news/2026/02/25/om-price-soars-amid-mantra-chain-upgrade-rebrand/); [Kraken notice](https://support.kraken.com/se/articles/mantra-om-migration). MANTRA Chain is its own Cosmos L1. I found no Binance-specific notice on how it handled the swap: whether the ticker is now MANTRA on Binance is a **gap**.
- **G (Gravity by Galxe):** Binance opened G/USDT and G/TRY on 19 Jul 2024 after the 1 GAL = 60 G swap — [Blockchain.news](https://blockchain.news/news/binance-support-galxe-token-swap-rebranding-gravity). A secondary source says **Gravity L1 mainnet went live 21 Jul 2026** (chain ID 127001), and the old Alpha Mainnet (an Arbitrum Orbit L2) is being wound down, with assets to be moved before 1 Nov 2026 — [Yellow.com](https://yellow.com/asset/g). This rests on a single secondary source. The `gravity-sdk` repo is active (see Q4).

### Inferences
- Of the 13 that pass, the risk ordering on Binance is roughly INIT (Monitoring Tag) > MOVE (history of trading suspensions) > OSMO (merger proposal could retire the token) > SAGA, BB, MANTRA (low liquidity after exploits or crashes).
- G and MOVE only became "own L1" in July 2026 and Dec 2025 respectively. Earlier classifications of them as L2s are out of date.

### Gaps
- No direct read of the Binance spot symbol list or the current Monitoring Tag list, because the Binance API is blocked. The pipeline's `s2` step should confirm the 13 tickers, including whether OM or MANTRA is the live symbol.
- Which AXL pair was removed on 5 Jun 2026, and the year of the SAGA/FDUSD removal.

## Q2. Post-quantum readiness

### Takeaway
Only **IoTeX** has a concrete chain-level PQ programme: the SPP Wallet on testnet, the EIP-7693 proposal for backward-compatible migration on EVM chains, the IIP-Qubits proposal, and a reported IIP-64 plan to move to ML-DSA-65. That puts it at **testnet / roadmap**. For HYPE the only PQ activity is third-party and at the application layer (qVAULT, using Falcon). None of the Cosmos-SDK chains checked has adopted Cosmos SDK v0.55, which added ML-DSA-65 support: Osmosis is on an SDK 0.50 fork and Initia bumped to SDK 0.53 in Apr 2026. No PQ signal was found for RUNE, CHZ, AXL, DYM, SAGA, MOVE, BB, MANTRA or G.

### Cited Findings
**Cosmos context**
- The Cosmos SDK v0.55.0 + CometBFT v0.40.0 release (the "Ledger Security 2026.1" release family) adds ML-DSA-65 (FIPS 204) for account and consensus keys. Validators rotate keys in place with MsgRotateConsPubKey. A chain counts as post-quantum once validators holding 2/3 of voting power have rotated. Adoption is opt-in for each chain. EVM chains cannot yet move user accounts (eth_secp256k1) to PQ keys — [Cosmos docs: post-quantum keys](https://docs.cosmos.network/sdk/next/keys/post-quantum-keys); [v0.55 release](https://docs.cosmos.network/sdk/next/upgrade/v0.55-release); Crypto Times, 8 Oct 2026 — [Crypto Times](https://cryptotimes.io/2026/10/08/cosmos-moves-to-post-quantum-cryptography-with-new-ledger-update)

**Per coin**
- **IOTX: testnet / roadmap.**
  - IoTeX frames its approach as "Cryptographic Agility". It says its SPP Wallet is "live on Testnet" with backward-compatible quantum resistance, and it is promoting **EIP-7693** for backward-compatible PQ migration on EVM chains. The work is led by Head of Research Dr. Xinxin Fan — [IoTeX blog (search snippet; page blocked)](https://iotex.io/blog/future-proofing-real-world-ai-iotexs-long-term-vision-for-post-quantum-security)
  - The **IIP-Qubits** "Quantum-Resistant Upgrade Initiative" states that the ECC used for addresses, validator identity and signatures is vulnerable to Shor's algorithm, and that the team is "working closely with pQCee on the testnet integration" — [IoTeX forum (snippet; page blocked)](https://community.iotex.io/t/iip-qubits-quantum-resistant-upgrade-initiative-qri/15864)
  - A Binance Square post of unknown date describes **IIP-64**, a migration from secp256k1 to **ML-DSA-65**. This was not verified at the primary source — [search summary, IoTeX Binance Square profile](https://www.binance.com/es-AR/square/profile/iotex_network)
  - ETSI/IQC poster "Performing post-quantum transactions on IoTeX", presented by Teik Guan Tan (pQCee) — [ETSI](https://www.etsi.org/posters-demo-presenters/performing-post-quantum-transactions-on-iotex-an-evm-compatible-blockchain/)
  - Co-founder Raullen Chai said ML-KEM and ML-DSA remain secure, commenting on Anthropic's quantum-attack research — [KuCoin flash](https://www.kucoin.com/news/flash/iotex-co-founder-comments-on-anthropic-s-quantum-attack-research)
  - The last 5 `iotex-core` commits (to 4 Dec 2026) show no PQ-related change — [GitHub](https://github.com/iotexproject/iotex-core/commits/master)
- **HYPE: no native plan (none found).** HyperEVM uses secp256k1 ECDSA. The only PQ products are third-party:
  - qLABS' **qVAULT**, which it says is secured with **Falcon**, plus the qONE token, which has traded on Hyperliquid since Feb 2026. A chain profile describes this as an "application-layer overlay deployed without protocol-level Hyperliquid changes". These are vendor claims with no independent audit found — [Blockonomi](https://blockonomi.com/qvault-opens-early-access-for-post-quantum-self-custody-on-hyperliquid/); [LayerQu profile](https://layerqu.pages.dev/chains/hyperliquid/); [BlockEden](https://blockeden.xyz/blog/2026/03/10/nist-post-quantum-cryptography-blockchain-migration/)
  - 01 Quantum's L1 Migration Toolkit, which reportedly lists Hyperliquid among its target chains. I could not confirm that it has shipped — [The Quantum Insider](https://thequantuminsider.com/2026/02/03/01-quantum-quantum-resistant-blockchain-toolkit/)
- **RUNE: none found.** THORChain vaults use a fork of Binance's tss-lib (GG20 threshold ECDSA). That is classical cryptography, and the fork was the attack vector in May 2026 — [QuillAudits](https://quillaudits.com/blog/hack-analysis/thorchain-gg20-hack); [Blockworks](https://blockworks.com/insights/thorchain-exploit). After the exploit, the TSS library is "temporarily closed source" — [THORChain blog](https://blog.thorchain.org/thorchain-path-to-restart-v3-19-soda-labs-and-hardening-the-vaults)
- **OSMO: not adopted.** `go.mod` on main requires cosmos-sdk v0.50.15, replaced by the fork `osmosis-labs/cosmos-sdk v0.50.14-v30-osmo`, with cometbft v0.38.26. That is not v0.55 / v0.40 (fetched 2026-12-05) — [GitHub go.mod](https://github.com/osmosis-labs/osmosis/blob/main/go.mod)
- **INIT: not adopted.** The latest SDK bump in the commit history is "!bump(sdk): 0.53 (#513)" on 29 Apr 2026, with no v0.55 or ML-DSA commits — [GitHub](https://github.com/initia-labs/initia/commits/main)
- **AXL, DYM, MANTRA, SAGA:** These are Cosmos-SDK chains. Their recent commit titles show no v0.55 or ML-DSA work, and a search found no adoption announcement — [Axelar](https://github.com/axelarnetwork/axelar-core/commits/main); [Dymension](https://github.com/dymensionxyz/dymension/commits/main); [MANTRA](https://github.com/MANTRA-Chain/mantrachain/commits/main). Status: none found.
- **CHZ, MOVE, BB, G:** No PQ signal found. For MOVE: Movement is an Aptos-derived MoveVM chain, and Aptos-family account abstraction could in principle allow key rotation, but I found no Movement-specific PQ statement. This is inference only.

### Inferences
- IoTeX's design, which is backward-compatible and adds PQ to existing EVM addresses through EIP-7693, is the kind of crypto-agility the project's criterion #1 rewards. It is still not live on mainnet.
- The Cosmos chains in this batch (OSMO, INIT, AXL, DYM, MANTRA, SAGA, RUNE) have a ready upgrade path to ML-DSA-65 through SDK v0.55. As of 2026-12-05, none of them is shown to have taken it. Osmosis and Initia are verifiably behind, on SDK 0.50 and 0.53.

### Gaps
- IoTeX: publication dates of the blog post, IIP-Qubits and IIP-64, and whether IIP-64 passed a vote. The iotex.io and community.iotex.io hosts were blocked.
- I did not read the go.mod files of axelar-core, dymension, mantrachain or thornode for their SDK versions.

## Q3. Supply: hard cap, % circulating, inflation, unlocks

### Takeaway
Fixed-cap coins: **IOTX** (10B, about 94% circulating), **INIT** (1B, about 20–27% circulating), **BB** (2.1B), **RUNE** (cap burned down from 500M to roughly 354–360M), and **HYPE** (1B, by general knowledge only; not sourced here). Inflationary: **CHZ** (5.53%/yr from May 2026, cap removed in 2024), **DYM** (dynamic, 2% floor), **AXL** (inflation figures conflict). MOVE, MANTRA, G, SAGA and OSMO supply could not be sourced in budget. Aggregator figures conflict widely and could not be fetched directly.

### Cited Findings
- **HYPE:**
  - On 6 Nov 2026 the vesting calendar listed 9.92M HYPE, but the team released only 180,000 (about 1.8%). Price was $80.62 on 5 Nov 2026 per CoinGecko — [CryptoTicker](https://cryptoticker.io/en/hyperliquid-team-unlock-180000-hype/)
  - Circulating supply conflict: 239.4M (CoinGecko, via CryptoTicker) vs 484.74M "released supply" (Coinotag) — [Coinotag](https://en.coinotag.com/hyperliquid-unlocks-180000-hype-core-contributors-november-6)
  - Market-cap context: "HYPE nears $21B market cap" around 24 Sep 2026 — [CoinStats news](https://coinstats.app/news/769d1cf14ead8e0bb72d9d53c6afb7367fa0dd8a5f3155bb06b79101b773ccb8_Binances-Hyperliquid-listing-goes-live-Sept-24-as-HYPE-nears-21B-market-cap)
- **RUNE:**
  - The original 500M max supply is "continuously decreasing due to the Burn" — [THORChain blog](https://blog.thorchain.org/under-the-hood-rune-supply)
  - Upgrade v3.17.0 (ADR-023) burned about 65M RUNE from the Protocol Reserve, cutting total supply from about 425M to about 360M, with about 351M circulating — [OurCryptoTalk](https://ourcryptotalk.com/news/thorchain-burns-65m-rune-total-supply-360m)
  - DeFiLlama shows a max supply of 353.84M — [DeFiLlama](https://defillama.com/token/rune)
  - From 23 Sep 2026, 20% of system income goes to Protocol-Owned Liquidity and the burn was cut to 1% (per THORChain blog, via search snippet) — [THORChain blog](https://blog.thorchain.org/under-the-hood-rune-supply)
  - No inflation. Circulating supply is about 97% of total.
- **IOTX:**
  - Max supply 10B. Circulating 9,441,368,550 (Invezz, Jul 2026) — [Invezz](https://invezz.com/ca/markets/crypto/iotx/); [CMC (snippet)](https://coinmarketcap.com/currencies/iotex/)
  - IOTX is burned for ioID device registration fees (secondary source) — [Blockchain Reporter (snippet)](https://blockchainreporter.net/iotex-price-prediction-how-tangible-is-the-future-road-map-of-iotex/)
- **CHZ:**
  - The old 8.888B cap was replaced by inflation in the May 2024 "Dragon8" hard fork (Tokenomics 2.0). Inflation was 8.80% in year 1 and 7.20% in year 2, and is 5.53% in year 3, which started May 2026. Supply is projected to pass 15B by year 14, offset by an EIP-1559 burn plus 10% of Fan Token proceeds. Circulating supply was about 10.62B on 19 Nov 2026 (CoinGecko, via secondary). **No hard cap** — [CoinStats explainer](https://coinstats.app/news/30f61a037121619950ef9a206609339c7a1b4f3f4989173a255fc77b542cc719_What-Is-Chiliz-Fan-Tokens-the-Chiliz-Chain-and-106-Billion-CHZ/); [Chiliz](https://www.chiliz.com/?p=15539)
- **AXL:**
  - Total supply 1,070,075,609 vs circulating 301,937,372 (CMC snippet, undated) vs 1.258B circulating (DeFiLlama). This is a conflict.
  - Inflation was "around 11.5%" plus 0.75% per verified chain, with a proposal to cut it and add a burn (undated). DeFiLlama says base staking inflation has since been set to zero.
  - Sources — [Blockworks](https://blockworks.co/news/axelear-tokenomics-axl-overhaul-deflationary-blockchain-integration); [DeFiLlama](https://defillama.com/universal-token-rating/token/axelar); [MEXC](https://www.mexc.com/price/AXELAR/tokenomics)
  - Community vesting ran from Sep 2022 to 27 Sep 2026, so it has now ended — [TokenRadar](https://tokenradar.ai/tokens/axelar-network/tokenomics)
  - **No hard cap.**
- **DYM:**
  - Issuance is dynamic, based on staking ratio, with a 2% annual minimum — [Dymension docs](https://docs.dymension.xyz/learn/dym/supply)
  - Supply about 1.049–1.058B, with 327–427M circulating (undated Coinbase snapshots) — [Coinbase converter](https://www-marketing.coinbase.com/converter/axl/dym)
  - **No hard cap.**
- **INIT:**
  - Fixed 1B supply — [Initia docs](https://docs.initia.xyz/home/core-concepts/init-token/tokenomics.md)
  - Circulating supply reported as about 196.8–207.7M by CMC, The Block and DeFiLlama, vs about 270M by Tokenomics.com in Jun 2026 — [Tokenomics.com](https://app.tokenomics.com/tokenomics/initia/unlocks); [DeFiLlama](https://defillama.com/unlocks/initia)
  - Investor cliff (38.1M) and contributor cliff (37.5M) were **postponed from 24 Apr 2026 to 24 Apr 2027**, per an Initia post on X dated 27 Apr 2026 — [Tokenomist updates](https://tokenomist.ai/initia/updates)
  - Market cap is a small fraction of FDV, with about 79% of supply still locked.
- **BB:**
  - Max supply 2.1B. Circulating supply conflicts: 409.5M "unlocked" (19.5%, Tokenomist) vs 1.24B (CMC).
  - Next cliff: 11 Dec 2026, 29.93M BB (investors, team and advisors), plus about 1.41M BB per week in staking rewards.
  - All-time low $0.00467 on 21 Nov 2026 (CMC).
  - A buyback was announced in Aug 2025, with 5M BB bought per a May 2026 page.
  - Sources — [DeFiLlama unlocks](https://defillama.com/unlocks/bouncebit); [Tokenomist](https://tokenomist.ai/bouncebit/tokenomics); [CMC AI](https://coinmarketcap.com/cmc-ai/bouncebit/latest-updates/)
- **MANTRA (OM):**
  - About 7% of OM was left unmigrated as ERC-20 after the 15 Jan 2026 deadline and may be stuck — [Binance Square (snippet)](https://www.binance.com/ar/square/post/35124303037041)
  - Late Feb 2026: OM was about $0.066, with market cap just under $80M — [Invezz](https://invezz.com/news/2026/02/25/om-price-soars-amid-mantra-chain-upgrade-rebrand/)
- **G:**
  - Initial allocation was 10B G on Ethereum plus 2B G on BNB Chain. Market-cap figures from sources range from about $1.5M to $25M, a conflict — [Yellow.com](https://yellow.com/asset/g)
- **RON (dropped):** inflation cut about 9x at the L2 migration — [KuCoin](https://www.kucoin.com/news/flash/ronin-completes-ethereum-l2-migration-and-adjusts-ron-tokenomics)

### Inferences
- Under criterion #2 (capped supply like BTC), likely passes are IOTX, RUNE, INIT and BB. HYPE probably also passes (1B cap), but it was not sourced in this batch. CHZ, AXL and DYM fail, being inflationary with no cap.
- For INIT and BB, low float and continuing cliffs mean a large gap between market cap and FDV.

### Gaps
- HYPE max supply and FDV, MOVE (10B?), G max supply, SAGA inflation, OSMO supply after the Dec 2026 removal of developer rewards from mint, and MANTRA supply after the 1:4 split. None could be sourced within the search budget, and the aggregator hosts were blocked.

## Q4. Alive and well-regarded: GitHub, delivered upgrades, red flags

### Takeaway
Repos with a commit within 90 days (cutoff ~2026-09-06): THORChain, IoTeX, Osmosis, Dymension, Gravity, MANTRA, Axelar, Chiliz and Initia. Stale or unverifiable: Saga (core `ssc` last commit Jan 2026), BounceBit (chain node last updated Apr 2025) and Movement (no public repos). Hyperliquid's core is closed-source; its public node repo was last updated in Aug 2026. Major red flags in 2025–2026: THORChain's ~$10M exploit (May 2026), SagaEVM's ~$7M exploit (Jan 2026), MANTRA's ~90% crash (Apr 2025), Movement's market-maker dumping scandal, and INIT's Monitoring Tag.

### Cited Findings
**Latest GitHub commits** (fetched 2026-12-05)
- THORChain `thornode` (develop): 3 Dec 2026, "feat: vendor Cosmos EVM EIP-712 codecs…" — [GitLab atom](https://gitlab.com/thorchain/thornode/-/commits/develop?format=atom)
- IoTeX `iotex-core`: 4 Dec 2026 — [GitHub](https://github.com/iotexproject/iotex-core/commits/master)
- Osmosis: 2 Dec 2026. Also 1 Dec 2026 "feat(mint): remove developer rewards from mint distribution", and a v33 upgrade in preparation — [GitHub](https://github.com/osmosis-labs/osmosis/commits/main)
- Dymension: 1 Dec 2026 (proof-of-liveness heartbeat gate) — [GitHub](https://github.com/dymensionxyz/dymension/commits/main)
- Gravity `gravity-sdk`: 3 Dec 2026 — [GitHub](https://github.com/Galxe/gravity-sdk/commits/main)
- MANTRA `mantrachain`: 16 Nov 2026 — [GitHub](https://github.com/MANTRA-Chain/mantrachain/commits/main)
- Axelar `axelar-core`: 17 Nov 2026. v1.6.0 released 2 Oct 2026 — [GitHub](https://github.com/axelarnetwork/axelar-core/commits/main)
- Chiliz `v2`: repo updated 19 Oct 2026 (organisation-page date, not a commit page) — [GitHub org](https://github.com/chiliz-chain)
- Initia `initia`: 29 Sep 2026 — [GitHub](https://github.com/initia-labs/initia/commits/main)
- Hyperliquid `node` (configs and binaries; the core is closed-source): 10 Aug 2026 — [GitHub](https://github.com/hyperliquid-dex/node/commits/main)
- Saga `ssc`: last commit 7 Jan 2026. The organisation page shows `ssc` updated 9 Mar 2026 and `cosmos-evm` 24 Aug 2026. **Core chain repo >90 days** — [GitHub ssc](https://github.com/sagaxyz/ssc/commits/main); [org](https://github.com/sagaxyz)
- BounceBit `bouncebit-chain-node`: updated 20 Apr 2025. The only 2026 activity is `bitswap_v3_sdk` (18 Mar 2026). **Stale** — [GitHub org](https://github.com/BounceBit-Labs)
- Movement `movementlabsxyz`: "This organization has no public repositories." **Cannot verify** — [GitHub](https://github.com/movementlabsxyz)

**Upgrades delivered and red flags**
- **THORChain:**
  - On 15 May 2026, unauthorised outbound transactions drained one vault of about $10M before the network paused — [THORChain exploit report](https://blog.thorchain.org/thorchain-exploit-report-2)
  - Root cause attributed to an unpatched GG20 flaw in THORChain's tss-lib fork — [QuillAudits](https://quillaudits.com/blog/hack-analysis/thorchain-gg20-hack)
  - Restart plan v3.19, working with Soda Labs, includes vault hardening — [THORChain blog](https://blog.thorchain.org/thorchain-path-to-restart-v3-19-soda-labs-and-hardening-the-vaults)
  - The 65M RUNE burn (v3.17.0) was delivered — [OurCryptoTalk](https://ourcryptotalk.com/news/thorchain-burns-65m-rune-total-supply-360m)
- **SAGA:**
  - SagaEVM was paused at block 6,593,800 on 21 Jan 2026 after an exploit of about $7M. Saga Dollar depegged to $0.75 and TVL fell from $37M to $16M within 24h. Saga said the SSC mainnet was not affected — [Cointelegraph](https://cointelegraph.com/news/saga-pauses-sagaevm-after-7m-exploit); [Forklog](https://forklog.com/en/saga-blockchain-hacked-7-million-stolen-stablecoins-depegged/)
  - Mars Protocol shut down in the aftermath — [BeInCrypto](https://beincrypto.com/saga-blockchain-exploit-mars-protocol-shutdown)
  - I found no restart report or post-mortem.
- **MANTRA (OM):**
  - Crashed more than 90% on 13 Apr 2025, from about $6.30 to under $0.50, with about $71.8M in liquidations. About 43.6M OM ($227M) had been deposited to Binance and OKX beforehand, and critics noted the team reportedly controls about 90% of supply — [The Block](https://www.theblock.co/post/350665/layer-1-mantras-token-falls-90-in-sudden-crash-community-lead-denies-rug-pull-accusations); [CMC Academy](https://coinmarketcap.com/academy/article/mantra-token-plunges-90percent-after-dollar227-million-moved-to-exchanges-sparking-liquidity-and-insider-dumping-concerns); [Cointelegraph](https://cointelegraph.com/news/mantra-om-token-collapsed-24-hours)
  - Delivered since: chain v7.0.0 with the OM→MANTRA swap on 3 Mar 2026 — [Invezz](https://invezz.com/news/2026/02/25/om-price-soars-amid-mantra-chain-upgrade-rebrand/)
- **MOVE:**
  - The Block (2 Jun 2026) reports that the token-dumping scandal involved a market maker that controlled 66M MOVE (about 5% of supply), and that the project is pivoting to an L1 — [The Block](https://www.theblock.co/post/403264/movement-seeks-new-life-as-layer-1)
  - M1 L1 mainnet delivered 22 Dec 2025 — [press release](https://markets.financialcontent.com/bpas/article/gnwcq-2025-12-22-movements-m1-mainnet-goes-live-the-peoples-chain-is-here)
- **IOTX:**
  - In Feb 2026, a bridge incident involving CIOTX led to IIP-56, which voted to permanently deprecate CIOTX and close the affected bridges (secondary source) — [Invezz (snippet)](https://invezz.com/ca/markets/crypto/iotx/)
- **INIT:** Monitoring Tag from 20 Nov 2026 (see Q1). The Tokenomist log shows the 2026 investor and contributor cliffs were postponed to 2027 — [Tokenomist](https://tokenomist.ai/initia/updates)
- **G:**
  - Gravity L1 mainnet launched 21 Jul 2026, with an Alpha hardfork on 27 Jul 2026 per node v1.8.0 — [Yellow.com](https://yellow.com/asset/g)
  - `gravity-sdk` commit on 28 Oct 2026: "fix(consensus): verify Oracle quorum certificates before execution" — [GitHub](https://github.com/Galxe/gravity-sdk/commits/main)
- **HYPE:**
  - Spot listing on Binance in Sep 2026, and the Seed Tag was reportedly removed in Nov 2026 (both point to growing exchange acceptance) — see Q1
  - The team released only 180k of the 9.92M HYPE scheduled for 6 Nov 2026 — [CryptoTicker](https://cryptoticker.io/en/hyperliquid-team-unlock-180000-hype/)
  - No PQ red flags, and no exploit found in this pass. Third-party PQ product claims are unaudited.
- **CHZ:** Price about $0.0098 on 19 Nov 2026, about 99% below its Mar 2021 high (secondary) — [CoinStats explainer](https://coinstats.app/news/30f61a037121619950ef9a206609339c7a1b4f3f4989173a255fc77b542cc719_What-Is-Chiliz-Fan-Tokens-the-Chiliz-Chain-and-106-Billion-CHZ/)
- **BB:** All-time low $0.00467 on 21 Nov 2026 — [CMC AI](https://coinmarketcap.com/cmc-ai/bouncebit/latest-updates/)

### Inferences
- Combining the three criteria in this batch:
  - **IOTX** is the only coin with PQ work on testnet, a fixed cap with about 94% circulating, and an active repo (4 Dec 2026). It is the strongest candidate.
  - **RUNE** has a capped and shrinking supply and an active repo, but no PQ work and a serious 2026 exploit.
  - **INIT** has a fixed cap and an active repo, but no PQ work and a Monitoring Tag.
  - **HYPE** is strong on activity and market standing, but has no native PQ work.
- Saga, BounceBit and Movement fail criterion #3 as the pipeline's `s4` step would measure it, unless the main repo is elsewhere. For BB and MOVE the active code may be private.

### Gaps
- Hyperliquid's activity cannot be measured from GitHub because the core is closed-source. `s4` will under-score it.
- I did not search for analyst or community sentiment for each coin beyond the red-flag events above.
- Whether Saga's EVM chainlet has restarted, and whether THORChain fully resumed trading after the May 2026 halt.
