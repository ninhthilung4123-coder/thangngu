# Newer post-quantum-focused projects with a tradable coin (2024–2026), as of 2026-12-05

Scope: Naoris (NAORIS, now "NaoX"), Quranium (QRN), plus discovered projects: Quantus Network (QTC), QoreChain (QOR), 01 Quantum / qLABS (qONE), Tidecoin (TDC), and BTQ Technologies (no coin; noted for completeness). Excluded per brief: QRL, Abelian, Cellframe, QANplatform, Mochimo, xx network, and large L1s.

**Method caveat:** In this session, WebFetch was blocked for almost every news and data site (coinmarketcap, coingecko, cryptorank, binance.com, thequantuminsider, coindesk, beincrypto, naorisprotocol.com). Only github.com could be fetched. So:
- Market and supply figures come from search-result snippets of aggregator pages, and those snapshots are often stale or conflicting. Each one is dated where possible.
- GitHub facts were fetched directly on 2026-12-05.
- Treat every market number as "approximate, check live".

---

## 1. Discovery: which newer PQ projects have a tradable coin?

### Takeaway
Since 2024, only a handful of new "post-quantum" projects have shipped a coin that actually trades:
- **Naoris/NaoX:** Binance Alpha and Futures, ERC-20/BEP-20 token.
- **Quantus:** PoW L1 with a 21M cap, mainnet 9 Sep 2026.
- **QoreChain:** MEXC only.
- **qONE:** Hyperliquid DEX, micro-cap.
- **Tidecoin:** 2020-era PoW, tiny liquidity.

Quranium has a mainnet claim but **no trading token** as of the latest data found. BTQ is a listed stock, not a coin. None of these is on Binance spot.

### Cited Findings
- The CoinMarketCap "quantum-resistant" category page exists, but it could not be fetched here — [CMC](https://coinmarketcap.com/view/quantum-resistant)
- Sector roundups (early 2026) name QRL, IOTA, Tidecoin (TDC, market cap ~$3M), QANplatform, xx, Nervos and ABEL/QUBIC as gainers. They also flag that many lists are sponsored, and that qONE coverage is presale promotion — [BeInCrypto](https://beincrypto.com/quantum-resistant-tokens-market-2026); [CoinDesk 2026-04-01](https://www.coindesk.com/markets/2026/04/01/the-first-winners-of-the-quantum-crypto-debate-are-already-clear-and-some-of-them-are-up-50); [CoinCodex](https://coincodex.com/article/83926/quantum-resistant-crypto-coins/)
- **BTQ Technologies (BTQ):**
  - It is a public company on Cboe Canada — [Cboe](https://www.cboe.com/ca/equities/securities/BTQ/7778936475949090)
  - It launched a "Bitcoin Quantum" testnet on 2026-01-12 — [The Quantum Insider](https://thequantuminsider.com/2026/01/12/btq-technologies-launches-bitcoin-quantum-testnet/)
  - Testnet v0.3.0 deployed BIP 360 (P2MR) — [Nasdaq PR](https://www.nasdaq.com/press-release/btq-technologies-announces-first-deployment-bip-360-bitcoin-quantum-testnet-v030-2026)
  - QSSN is a stablecoin-settlement *framework* with hybrid ECDSA + Falcon-512 signatures. No QSSN token was found — [Seeking Alpha PR](https://seekingalpha.com/pr/20145368-btq-technologies-unveils-quantum-stablecoin-settlement-network-qssn)
- **BMIC:** a "post-quantum token" presale site that gives conflicting TGE dates on its own page (Q2 vs Q4 2026). Promotional only, not researched further — [bmiccrypto.info](https://bmiccrypto.info/post-quantum-blockchain-token-2026.html)

### Inferences
- For a Vietnamese retail investor using Binance, **none of these coins is buyable on Binance spot**. NAORIS is reachable only via Binance Alpha (in-wallet DEX access) and Futures.
- The others sit on MEXC, BigONE, NEAR Intents, Hyperliquid DEX or NonKYC.io: thin, higher-risk venues.

### Gaps
- I could not read the live CMC/CoinGecko category list to rule out other 2025–2026 PQ tokens. Fetch was blocked.
- I found no evidence on projects sometimes cited in this space (e.g. QuantumCoin/DogeProtocol, Pauli). They were not searched for budget reasons.

---

## 2. Naoris Protocol (NAORIS) — rebranded "NaoX Protocol" (2026)

### Takeaway
Naoris launched an invite-only "post-quantum L1" mainnet in early Apr 2026, using ML-DSA (FIPS 204) signatures. The tradable NAORIS, however, is an EVM token on Ethereum/BNB Chain. The chain itself is closed (permissioned validators) and its code is not public.
- About 15% of the 4B cap circulates (market cap roughly $18–21M mid-2026, FDV roughly $120–140M).
- Usage figures are self-reported.
- On Binance it is Alpha + Futures only.

### Cited Findings
**PQ readiness**
- The mainnet launched around 1–2 Apr 2026. All transaction signatures use ML-DSA (the NIST-standardised Dilithium, FIPS 204). One outlet names ML-DSA-87 — [Decrypt](https://decrypt.co/363207/naoris-launches-post-quantum-blockchain-bitcoin-ethereum); [crypto.news](https://crypto.news/naoris-launches-first-nist-approved-quantum-resistant/); [The Quantum Insider 2026-04-01](https://thequantuminsider.com/2026/04/01/naoris-protocol-launches-mainnet-introducing-post-quantum-layer-1-blockchain/)
- There is an "irreversible security transition": once an account adopts PQ keys, classical-signature transactions from it are blocked. PQ security applies only on Naoris's own chain — [Decrypt](https://decrypt.co/363207/naoris-launches-post-quantum-blockchain-bitcoin-ethereum)
- Access is invite-only, limited to validators and strategic partners. Developer and public access was to follow with SDKs and docs — [Crowdfund Insider](https://www.crowdfundinsider.com/2026/04/271318-naoris-protocol-mainnet-goes-live/); [Naoris blog](https://www.naorisprotocol.com/blog/naoris-protocol-deploys-post-quantum-mainnet-to-secure-global-digital-infrastructure)
- The company describes the chain as "fully EVM-compatible", with a "dPoSec" (decentralised proof-of-security) consensus — [Naoris blog](https://www.naorisprotocol.com/blog/naoris-protocol-deploys-post-quantum-mainnet-to-secure-global-digital-infrastructure)
- Testnet numbers are self-reported and unverified by Decrypt:
  - 106M PQ transactions and 603M "threats detected" — [Decrypt](https://decrypt.co/363207/naoris-launches-post-quantum-blockchain-bitcoin-ethereum)
  - "500k active users" in the first week — [LinkedIn](https://linkedin.com/company/naorisprotocol)
- The testnet ended on 2025-11-12 — [CMC updates](https://coinmarketcap.com/cmc-ai/naoris-protocol/latest-updates/)
- A critical (blog-style, low-weight) analysis says the invite-only mainnet publishes no TVL, fee or validator data, has no public dApps, and has thin docs — [indiebuidl blog](https://portfolio-indiebuidl.vercel.app/blog/naoris-protocol-naoris-post-quantum-sub-zero-layer-security-infrastructure)
- A Cyberscope audit page exists for the NAORIS *token contract*. I found no protocol-level audit of the L1 or its PQ implementation — [Cyberscope](https://www.cyberscope.io/audits/coin-naoris-protocol)

**GitHub (fetched 2026-12-05)**
- The org github.com/naoris-protocol has 25 repos. The only original repo shown is `naoris-token` (Solidity), last updated **2025-07-21**.
- The rest are 2022 forks (go-ethereum, Hyperledger Fabric, go-algorand). No public L1 or node code was visible, so it is **effectively closed-source** — [GitHub](https://github.com/naoris-protocol)

**Supply**
- Max supply is **4,000,000,000** NAORIS.
- Circulating is about 599.26M (~15%), per CoinGecko data relayed by Blockchain.com — [Blockchain.com](https://www.blockchain.com/explorer/assets/naoris)
- Bitrue gives 442.18M at TGE, which conflicts with the figure above — [Bitrue](https://www.bitrue.com/blog/naoris-token-tokenomics-allocation-and-distribution)
- Allocation per Bitrue (secondary source):
  - core contributors 20%
  - early backers 16.23%
  - public sale and airdrop 100% unlocked at TGE
  - team, backers and ecosystem: 12-month tranche, then a "5-year unlock" to 2030 — [Bitrue](https://www.bitrue.com/blog/naoris-token-tokenomics-allocation-and-distribution)
- Automated unlock trackers listed NAORIS unlock events on 2026-08-21 and 2026-09-12 (categories include Seed, Team, Foundation and Strategic Partners) — [AInvest 08-21](https://www.ainvest.com/news/token-unlock-watch-8-tokens-scheduled-unlock-421-295-51-combined-08-21-2608/); [AInvest 09-12](https://www.ainvest.com/news/token-unlock-watch-10-tokens-scheduled-unlock-14-851-518-16-combined-09-12-2609/)
- RootData says the top 10 addresses hold about 99% of supply. It also reports the rebrand to NaoX in Jul 2026 — [RootData](https://www.rootdata.com/projects/detail/NaoX%20Protocol?k=NDg0Mg%3D%3D)
- CoinGecko lists it as "NaoX Protocol (NAORIS)" — [CoinGecko](https://www.coingecko.com/en/coins/naox-protocol/eth)
- The tradable token is an ERC-20 (Ethereum contract 0x1b379a79…80cc) and also exists on BNB Chain. Etherscan showed about $124M "on-chain market cap", an FDV-style figure (date not shown) — [Etherscan](https://etherscan.io/token/0x1b379a79c91a540b2bcd612b4d713f31de1b80cc); [Phantom](https://phantom.com/tokens/bnb/0x1b379a79c91a540b2bcd612b4d713f31de1b80cc)

**Market and liquidity**
- Binance page (updated 2026-07-13): price $0.0349, market cap $20.9M — [Binance price page](https://www.binance.com/cs/price/naoris-protocol)
- CoinGecko snapshot: market cap $18.0M; Coinbase: $18.7M — [CoinGecko](https://www.coingecko.com/en/coins/naoris-protocol); [Coinbase](https://www.coinbase.com/price/naoris-protocol)
- At mainnet launch (Apr 2026) the market cap was about $36M — [Decrypt](https://decrypt.co/363207/naoris-launches-post-quantum-blockchain-bitcoin-ethereum)
- 24h volume is inconsistent across trackers: $0.7M (TradingView) to $3.5M (CMC), dates unclear. Phantom showed $39K/day on BNB Chain DEX on 2026-11-13 — [TradingView](https://in.tradingview.com/symbols/NAORISUSD/); [Phantom](https://phantom.com/tokens/bnb/0x1b379a79c91a540b2bcd612b4d713f31de1b80cc)
- **Binance:** listed on Binance Alpha and on a NAORISUSDT perpetual (up to 50x) from 2025-07-31. Binance states that Alpha tokens are not listed on the Binance Exchange (spot) — [Binance announcement](https://www.binance.com/en/support/articles/5283c247c18640228013647ae95333a4)
  - I found no 2026 delisting notice naming NAORIS, though I could not read every notice — [same search; Binance delist notices](https://www.binance.com/en/support/announcement/detail/c045753243994cfcba6a22563389e910)
- Other venues with price pages: MEXC, KuCoin and Bitrue (pages exist; pair status not verified) — [MEXC](https://www.mexc.com/price/NAORIS/tokenomics); [KuCoin](https://www.kucoin.com/price/NAORIS)

**Team, funding, sentiment**
- **2022 raise:** $11.5M (equity + token), with Tim Draper/Draper Associates as a lead — [CoinDesk 2022](https://coindesk.com/business/2022/07/27/cybersecurity-protocol-naoris-raises-115m-to-to-build-decentralized-proof-of-security-consensus-mechanism/)
  - A 2025 Naoris press release instead claims "$31M in 2022", so the sources conflict — [The Block PR](https://www.theblock.co/press-releases/naoris-protocol-raises-3m-in-strategic-round-led-by-mason-labs-356189)
- **2025 raise:** $3M strategic round led by Mason Labs (2025-05-29) — [The Block PR](https://www.theblock.co/press-releases/naoris-protocol-raises-3m-in-strategic-round-led-by-mason-labs-356189)
- The company is Portugal-based (Porto) — [Barchart/Chainwire](https://www.barchart.com/story/news/32622602/naoris-protocol-raises-3m-in-strategic-round-led-by-mason-labs)
- The TGE was delayed once (Naoris's own blog) — [Naoris blog](https://www.naorisprotocol.com/blog/the-naoris-protocol-tge-is-delayed-and-thats-a-good-thing-heres-why-d5836)
- Testnet "points" and referral codes were promoted on airdrop-farming sites. This is a typical sybil-farming pattern; no specific sybil incident was found — [AirdropAlert](https://airdropalert.com/airdrops/naoris-protocol-testnet/)
- Finbold (Dec 2025) said the platform was "yet to launch" and declined to assess its safety — [Finbold review](https://finbold.com/review/naoris-protocol-review/)
- **Status:** PQ signatures are **live on a permissioned/invite-only mainnet** that is closed-source and unaudited at protocol level. The **traded token itself is a classical ERC-20/BEP-20**, so it is not quantum-safe.

### Inferences
- The price fell from about $36M market cap (Apr 2026) to about $18–21M (Jul 2026), while 85% of supply is still locked with 2026–2030 unlocks. That points to sustained dilution pressure.
- The rebrand, the drop to tiny DEX volume (Nov 2026) and the lack of news found after spring 2026 suggest fading momentum. I found no data after Jul 2026 from a reliable tracker.

### Gaps
- No public validator count, or token-migration plan from ERC-20 to the native chain, was found.
- No current (Dec 2026) market cap or volume.
- Exact cliff dates are not confirmed from primary tokenomics (naorisprotocol.com was blocked).

---

## 3. Quranium (QRN)

### Takeaway
Quranium claims a mainnet since Feb 2025 using SLH-DSA (hash-based) signatures plus ML-KEM, and a QSafe wallet. But **QRN has no circulating supply and no exchange listing** as of the latest data (Aug–Oct 2026). Repeated listing targets (Jul 2025, H1 2026) slipped, and the public GitHub has no core-chain code. Status: **not investable via exchanges; PQ claims largely unverifiable.**

### Cited Findings
- **Mainnet and listing:** a press release on 2025-02-13 announced the mainnet and said QRN would list on major exchanges "from July 2025" — [The Quantum Insider](https://thequantuminsider.com/2025/02/13/quranium-officially-launches-its-mainnet/)
- **Algorithms:**
  - The CEO (Kapil Dhiman) says it uses ML-KEM for encryption and SLH-DSA (FIPS 205) for signatures — [BlockchainReporter interview](https://blockchainreporter.net/building-for-the-quantum-age-inside-quraniums-mission-with-ceo-kapil-dhiman/)
  - A CertiK blog post analyses Quranium's SLH-DSA adoption — [CertiK](https://www.certik.com/blog/post-quantum-signatures-part-3-inside-fips-205-through-quraniums-slh-dsa-adoption)
  - One analysis notes the SLH-DSA parameter set is not publicly disclosed, and that the only reconstructible PQ-signing network on-chain is a public testnet — [layerqu analysis](https://layerqu.pages.dev/chains/quranium/)
- **QSafe wallet:** launched 2025-06-11 on SLH-DSA/ML-KEM — [Crowdfund Insider](https://www.crowdfundinsider.com/2025/06/242851-qsafe-wallet-designed-for-quantum-era/)
- **GitHub (fetched 2026-12-05):** 6 visible repos.
  - The latest is Brand-Kit (2026-06-28).
  - "private" (last updated 2025-12-10) is a Monero C++ copy, with Monero's README and 12,292 commits and no PQ content.
  - The rest are smart-contract examples and a Hardhat script (2025) and a Trezor fork.
  - So there is **no public core-chain code** — [GitHub org](https://github.com/quranium); [quranium/private](https://github.com/quranium/private)
- **Supply:** max supply 2.1B QRN; circulating **0** — [CoinMarketCap](https://coinmarketcap.com/currencies/quranium/)
- **Presale:** opened on Republic in Feb 2026 at $0.0667/QRN, targeting $200K, with 10% unlocked at TGE and 10-month linear vesting. RootData (updated 2026-10-30) said TGE and listing were slated for H1 2026 — [RootData](https://www.rootdata.com/projects/detail/Quranium?k=MTk0MzM%3D); [Republic](https://republic.com/quranium)
  - Republic offering docs warn that QRN may trade below presale price — [Republic](https://republic.com/quranium)
  - The PR says the presale is "backed by Animoca and PwC" (marketing wording; the nature of the involvement was unverified) — [CoinStats](https://coinstats.app/news/4e3fed3e8bd112b382ea193ded1e58b31c96c3867dc3d3ea628dac2f483913b8_Quranium-Taps-Republic-Platform-for-Global-Token-PreSale-Backed-by-Animoca-and-PwC)
- **Not trading:**
  - MEXC page shows QRN "not listed" (stamp 2026-08-06) — [MEXC](https://www.mexc.com/zh-MY/price/QRN)
  - CryptoRank shows the IDO as TBA — [CryptoRank](https://cryptorank.io/ico/quranium)
- **Team:** founded 2024, HQ in Switzerland with offices in DMCC and Singapore, 50+ staff (self-described) — [LinkedIn](https://linkedin.com/company/quranium)
  - Crunchbase lists only a $10K grant as its last round — [Crunchbase](https://www.crunchbase.com/organization/quranium)

### Inferences
- The repeated missed TGE and listing dates, the Monero copy in the org, and the absence of core code are notable red flags.
- QRN fails the "tradable coin" condition for now.

### Gaps
- Whether a TGE happened between Oct and Dec 2026 is unconfirmed. The official site and X could not be fetched.
- No independent block explorer or usage data was found.

---

## 4. Quantus Network (QTC) — discovered

### Takeaway
Quantus has the strongest technical profile among the new entrants:
- PoW L1 (Substrate-based), mainnet since **2026-09-09**.
- ML-DSA signatures with its own Rust implementation, plus ZK "wormhole" privacy.
- **21M hard cap**, no premine mining advantage.
- Very active public GitHub (commits through late Nov/Dec 2026).

But the float is tiny: market cap about $13–32M against an FDV of about $0.2–1.6B, depending on tracker. It trades only on NEAR Intents and small CEXs (BigONE, SafeTrade).

### Cited Findings
- **Mainnet and PQ:**
  - Mainnet genesis was 2026-09-09. It is a PoW L1 using ML-DSA signatures "from block one" — [KuCoin News](https://www.kucoin.com/news/flash/quantus-launches-mainnet-with-post-quantum-cryptography-from-block-one); [Finbold](https://finbold.com/quantus-launches-mainnet-with-post-quantum-cryptography-from-block-one-as-quantum-threat-grows/); [RootData](https://www.rootdata.com/projects/detail/Quantus?k=MjU3MzY%3D)
  - One report notes PQ protection "does not yet cover all levels" — [Forklog](https://forklog.com/en/quantus-post-quantum-blockchain-token-launches-on-near-ecosystem/)
- **GitHub (fetched 2026-12-05):**
  - Org has 44 repos, recently updated:
    - `qp-rusty-crystals`: pure-Rust ML-DSA, 2026-12-04
    - `quantus-apps`: 2026-12-04
    - `chain` (Rust, 796 commits): 2026-11-30
    - `qp-zk-circuits`, `qp-plonky2` fork
    - `mldsa-fail-challenge`: 2026-11-28 — [GitHub org](https://github.com/Quantus-Network)
  - Latest `chain` main commits: 2026-11-16 (security-report scope), 2026-11-11 (vendor sc-executor), 2026-11-10 (wormhole leaf caps) — [commits](https://github.com/Quantus-Network/chain/commits/main)
  - The README references a QPoW consensus pallet, ZK wormhole (Poseidon Merkle tree) and an `audits` directory. Audit contents were not visible on the page — [chain repo](https://github.com/Quantus-Network/chain)
- **Supply:** hard cap **21,000,000 QTC**, distributed via PoW mining. Investor, founder and team genesis allocations have a **1-year lock, then 36-month linear vesting** — [Crunchbase/aggregated](https://www.crunchbase.com/organization/quantus-623a); [Forklog](https://forklog.com/en/quantus-post-quantum-blockchain-token-launches-on-near-ecosystem/)
- **Trading:** started 2026-10-06 on near.com / NEAR Intents (a NEP-141 representation) — [The Quantum Insider 2026-10-07](https://thequantuminsider.com/2026/10/07/quantus-launches-post-quantum-asset-qtc-on-near-com); [KuCoin News](https://www.kucoin.com/news/flash/quantum-proof-network-quantus-launches-qtc-token-on-near-intents)
  - BigONE QTC/USDT listing notice — [CoinCarp](https://www.coincarp.com/exchange/announcement/bigone-62918956035353-bigone-lists-quantus-qtc-usdt-tradi/)
- **Market data (conflicting; snapshot dates unclear, Oct–Nov 2026):**
  - CMC: market cap about $22.97M vs FDV about $1.54B — [CMC](https://coinmarketcap.com/currencies/quantus/)
  - DropsTab: about $32.0M — [DropsTab](https://dropstab.com/coins/quantus)
  - Finary price: €51.54 on 2026-11-11 — [Finary](https://finary.com/en/crypto/coins/quantus)
  - Circulating supply is about 270K–347K QTC (~1.3–1.7% of cap)
  - A Tapbit explainer (2026-10-10) flags the "very small float" risk — [Tapbit](https://www.tapbit.com/en/learn/article/quantus-coin-price-qtc-rally-small-float-risk-20261010)
- **Team and funding:** operator is Quantus Labs LLC (Wyoming filing 2025-06-02); CEO Christopher Smith. No reliable funding figure was found — [Crunchbase](https://www.crunchbase.com/organization/quantus-623a); [About page](https://quantus-website.pages.dev/about/)

### Inferences
- Of the projects reviewed, Quantus best matches all three of the user's criteria: live PQ on mainnet, a hard cap, and active GitHub.
- The extreme FDV/market-cap gap (around 50–70x) and illiquid venues mean high volatility, and future team/investor unlocks from about Sep 2027 onward. The cliff date is inferred from genesis plus 1 year, not confirmed.

### Gaps
- Audit firm and findings are unknown (the `audits` folder was not inspected).
- 24h volume figures are not available.
- No Binance listing of any kind was found.

---

## 5. QoreChain (QOR) — discovered

### Takeaway
QoreChain is a Cosmos-SDK-style PoS "quantum-safe, AI-native" L1:
- Mainnet 2026-06-07.
- ML-DSA-87 + ML-KEM-1024 + SHAKE-256, with hybrid signatures in "required" mode by default.
- Public Go code, very active.
- Listed only on MEXC (from 2026-08-20).

Red flags: commits appear to come from **one developer**; there is no public team page and no third-party audit; the PQC libraries ship as **precompiled binaries**; inflationary emission (17.5% in year 1) despite "fixed supply" claims elsewhere; and almost all coverage is paid press releases.

### Cited Findings
- **Mainnet and TGE:** both on 2026-06-07; presale 1–14 Jun 2026 at $0.02/QOR, 15% liquid at TGE with a 30-day cliff — [GlobeNewswire PR](https://www.globenewswire.com/news-release/2026/06/04/3306991/0/en/qorechain-launches-quantum-safe-ai-native-layer-1-mainnet-on-june-7-as-community-presale-opens.html)
- **MEXC listing:** QOR/USDT from 2026-08-20 13:00 UTC, with a 3M QOR Kickstarter airdrop — [HackerNoon PR](https://hackernoon.com/after-74-days-of-post-quantum-blocks-in-production-qorechains-qor-begins-trading-on-mexc-august-20); [MEXC pair](https://www.mexc.com/exchange/QOR_USDT)
- **README of `qorechain-core` (fetched 2026-12-05):**
  - Consensus: triple-pool PoS (RPoS/DPoS/PoS)
  - PQ: ML-DSA-87 signatures, ML-KEM-1024, SHAKE-256; hybrid classical + PQ, with "required" mode default on new chains
  - Emission: 17.5% (year 1) → 11% → 7% → 2% from year 5. A hard cumulative cap is only optional via governance.
  - Fee split: 30% burn
  - Apache-2.0 license, **but PQC libs and BPF engine are precompiled binaries under separate terms**
  - 754 commits; no audit mentioned — [GitHub qorechain-core](https://github.com/qorechain/qorechain-core)
- **Commits (fetched 2026-12-05):** the latest on main is 2026-11-24 (v3.2.8). All of the top 8 commits are by a single author ("liviuepure") — [commits](https://github.com/qorechain/qorechain-core/commits/main)
  - The org has 26 repos, all updated in November 2026 (explorer 2026-12-01) — [GitHub org](https://github.com/qorechain)
- **Supply (conflicting):**
  - 4.5B total/max per CoinPaprika and Blockspot — [CoinPaprika](https://coinpaprika.com/coin/qor-qorechain); [Blockspot](https://blockspot.io/coin/qorechain-qor/)
  - 250M per CoinStats, possibly a different "QOR Network" project — [CoinStats](https://coinstats.app/news/844d49ad2cbb06ca9aa1bca11604dc2641ecf1add3810f6d9bbefe5cffa415d2_QOR-Network-Tokenomics-250M-QOR-Supply--Allocation)
  - The README shows ongoing inflation, which contradicts "fixed supply" claims
- **Team and audit:** CoinStats notes there is no public team page ("launching soon") and no published third-party audit. Team vesting is a 12-month cliff, then 3-year linear — [CoinStats](https://coinstats.app/news/844d49ad2cbb06ca9aa1bca11604dc2641ecf1add3810f6d9bbefe5cffa415d2_QOR-Network-Tokenomics-250M-QOR-Supply--Allocation)
- **Market:** the June PR claimed about $27M launch market cap. No independent current market cap or volume was found — [HackerNoon](https://hackernoon.com/qorechain-launches-quantum-safe-ai-native-layer-1-mainnet-on-june-7-as-community-presale-opens)
- A BSC token contract for QOR also appears (on-chain DEX data shows about 1B tokens) — [Bitquery](https://dexrabbit.bitquery.io/bsc/token/0x6363556c61c33a4e100602d9e2b8d20280ed4444)

### Inferences
- PQ is **live by design in the code**, but it cannot be fully verified because the crypto libraries are closed binaries.
- The single-developer risk, anonymity, paid PR and MEXC-only liquidity fit a high-risk micro-cap profile.

### Gaps
- Real circulating supply, market cap and volume were not available (CMC/CoinGecko blocked).
- Team identity is unknown.

---

## 6. 01 Quantum / qLABS — qONE token — discovered

### Takeaway
qONE is a **utility token for a PQ "security protocol" layer** on Hyperliquid's HyperEVM, not an L1. Its parent, 01 Quantum, is listed on TSXV (ticker ONE) and the OTCQB (OONEF). It is a micro-cap (about $0.6M market cap, Nov 2026) that is down roughly 80% from its Feb 2026 high. PQ products (Quantum-Sig wallet, L1 Migration Toolkit) were announced, but delivery of the toolkit is unconfirmed. Status: **mostly roadmap/marketing for the token.**

### Cited Findings
- **TGE:** on HyperEVM, trading on the Hyperliquid DEX from 2026-02-06 — [Newsfile PR](https://www.newsfilecorp.com/release/283475/01-Quantum-and-qLABS-Announce-Live-Trading-of-qONE-Laying-the-Foundation-for-PostQuantum-Web3-Security); [The Quantum Insider 2026-02-11](https://thequantuminsider.com/2026/02/11/01-quantum-qlabs-security-protocol-token/)
- **L1 Migration Toolkit:** built on the "Quantum Crypto Wrapper", scheduled for end of March 2026. No delivery confirmation was found — [The Quantum Insider 2026-02-03](https://thequantuminsider.com/2026/02/03/01-quantum-quantum-resistant-blockchain-toolkit/); [Nasdaq PR](https://www.nasdaq.com/press-release/01-quantum-announces-launching-qone-token-and-quantum-resistant-layer-1-migration)
- **Quantum-Sig wallet:** smart-contract wallet with Quantum Inc., announced Dec 2025 — [The Quantum Insider 2025-12-11](https://thequantuminsider.com/2025/12/11/qlabs-quantum-sig-wallet/)
- **Market:**
  - Phantom: about $0.0042, market cap about $608K, circulating 145.0M of about 1B max (2026-11-19) — [Phantom](https://phantom.com/tokens/hyperevm/0x4f9e014f620d83b08342c8bdff3043fb2220b727)
  - CMC: ATH $0.0226 on 2026-02-12 — [CMC](https://coinmarketcap.com/currencies/qone/)
  - Launch coverage was sponsored/presale-style — [icobench](https://icobench.com/?p=26294)

### Inferences
- The token itself lives on a classical-crypto EVM chain. Its "quantum" value depends on enterprise products whose shipping status is unclear.
- It is a weak fit for the user's criteria.

### Gaps
- No GitHub was checked for qLABS (org URL unknown).
- Supply unlock schedule not found.

---

## 7. Tidecoin (TDC) — older (2020) PoW coin, re-noticed in 2026

### Takeaway
Tidecoin is a genuinely PQ-from-genesis, Bitcoin-style PoW coin:
- Falcon-512 has been live since Dec 2020, and ML-DSA was added in docs.
- About 21M cap, no premine, active GitHub (1.0.0rc4 release prep on 2026-11-23).

But market cap is only about $3M and liquidity is essentially one small exchange (NonKYC.io). It is outside the "2024–2026 launch" window; included because it was named in 2026 sector lists.

### Cited Findings
- Its whitepaper and docs say Falcon-512/1024 and ML-DSA-44/65/87 are used for signing, with Falcon-512 live on mainnet since December 2020 — [Tidecoin docs](https://docs-15j.pages.dev/protocol/whitepaper/)
- **Supply:** about 21M cap, no premine, ICO or dev allocation.
  - Mining: YespowerTIDE (CPU) in phase 1, then Scrypt AuxPoW merge-mining with Litecoin
  - Circulating about 18.9–19M (aggregators) — [Tidecoin tokenomics docs](https://docs-15j.pages.dev/learn/tokenomics/); [MEXC](https://www.mexc.com/price/TIDECOIN/tokenomics)
- **GitHub (fetched 2026-12-05):** latest master commits 2026-11-23 ("Prepare Tidecoin 1.0.0rc4 release") and 2026-11-22 (wallet fee fixes), with an rc3 release on 2026-11-15 — [commits](https://github.com/tidecoin/tidecoin/commits)
- **Market:** about $3M market cap (early 2026) — [BeInCrypto](https://beincrypto.com/quantum-resistant-tokens-market-2026)
  - CoinGecko names NonKYC.io as the main venue; other trackers show no markets — [CoinGecko](https://www.coingecko.com/en/coins/tidecoin); [Coinranking](https://coinranking.com/coin/aPmfc_GYW+tidecoin-tdc)

### Inferences
- Tidecoin meets the hard-cap, live-PQ and active-code criteria.
- But it is practically inaccessible to a Binance-based Vietnamese retail user, and liquidity risk is extreme.

### Gaps
- Team identity and current volume were not found. The aggregator pages are stale.

---

## 8. Cross-project comparison (all figures approximate; see dates above)

### Takeaway
None of these coins trades on Binance spot, so all of them would currently be **excluded by the pipeline's Binance-spot filter (`s2`)**.

| Coin | PQ status (shipped vs. claimed) | Hard cap | Float / FDV gap | Code open & active (2026-12-05) | Binance | Main venues |
|---|---|---|---|---|---|---|
| NAORIS (NaoX) | ML-DSA live on invite-only L1 (Apr 2026); traded token is classical ERC-20/BEP-20 | 4B | ~15% circulating; market cap ~$18–21M (Jul 2026) vs FDV ~$124M | No (only token repo, Jul 2025) | Alpha + Futures (since 2025-07-31), no spot | Binance Alpha/Futures, MEXC, KuCoin (pages) |
| QRN (Quranium) | Claims SLH-DSA + ML-KEM mainnet (Feb 2025); unverifiable | 2.1B | 0 circulating | No core code; Monero copy in org | None | Not trading (Republic presale) |
| QTC (Quantus) | ML-DSA live on PoW mainnet (Sep 2026) | 21M | ~1.5% circulating; market cap ~$13–32M vs FDV ~$0.2–1.6B | Yes, very active (Dec 2026) | None | NEAR Intents, BigONE, SafeTrade |
| QOR (QoreChain) | ML-DSA-87/ML-KEM-1024 live (Jun 2026); PQC libs closed binaries | No (inflationary; governance cap optional) | Unknown | Yes, active but single committer | None | MEXC |
| qONE (01 Quantum) | Token on HyperEVM; PQ products roadmap/enterprise | ~1B | ~15% circulating; market cap ~$0.6M (Nov 2026) | Not checked | None | Hyperliquid DEX |
| TDC (Tidecoin) | Falcon-512 live since 2020 | ~21M | ~90% mined | Yes, active (Nov 2026) | None | NonKYC.io |

Sources: see the per-project sections above.

### Inferences
- Projects that look technically genuine and alive (Quantus, Tidecoin) have tiny, illiquid markets.
- Projects with the most exchange access (Naoris) are closed-source, and their traded token is not itself PQ-protected.

### Gaps
- No live Dec 2026 prices or volumes, because every market-data site was blocked from fetch.
- The report writer should treat the market-cap and volume columns as indicative only.
