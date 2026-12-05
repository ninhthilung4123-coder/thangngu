# Group E: PoW and newer L1s on Binance (DASH, DCR, DGB, RVN, XEC, ZEN, SC, TAO, KAIA, BERA, S, A) plus a coverage check of Binance L1s, as of 2026-12-05

Research environment notes for the report writer:
- These hosts were blocked in this session, so I could not open their pages: coingecko.com (web and API), api.binance.com, data-api.binance.vision, cryptobriefing.com, decred.org, dashpay.github.io, monad.xyz, altcoinbuzz.io, toobit.com and crowdfundinsider.com. Facts from those domains come from search-engine snippets only and are marked "(snippet)".
- github.com pages could be fetched. All GitHub dates below come from the live commit pages, fetched on 2026-12-05.
- The 90-day activity cutoff is 2026-09-06.

## Q1. Post-quantum (PQ) readiness of each coin

### Takeaway
Of the 12 coins, only Bittensor (TAO) has real PQ code. It added ML-DSA-65, Falcon-512 and Falcon-1024 signatures plus optional key rotation, merged in Oct 2026. I could not confirm that this is active on mainnet, and audit fixes were still being merged on 3–4 Dec 2026. Decred has built-in signature-type agility (3 schemes plus versioned scripts) and PQ-secure mixing since 2022, but its signatures are not PQ and there is no PQ DCP. Kaia's only PQ item is a third-party commercial deal (BTQ QSSN, Sep 2026), not a protocol change. I found no PQ work for DASH, DGB, RVN, XEC, ZEN, SC, BERA, S or A beyond analysis documents or forum talk.

### Cited Findings

**TAO (Bittensor): code merged, mainnet status unverified ("testnet/rolling out")**
- The update adds ML-DSA-65 (NIST FIPS 204), Falcon-512 and Falcon-1024 for hotkeys and coldkeys. It covers TAO transfers, staking, validator weight-setting, multisig and proxy accounts (snippet) — [CryptoBriefing](https://cryptobriefing.com/bittensor-quantum-resistant-wallet-signatures/); [RootData](https://www.rootdata.com/news/818941); [Phemex](https://phemex.com/news/article/bittensor-launches-quantumresistant-wallet-with-postquantum-signatures-and-automatic-key-rotation-102630)
- Optional key rotation: once a signed transaction is recorded on-chain, the wallet switches to a new signing key and the old key stops working. Enabling rotation requires registration and a permanent lock of 0.2 TAO. A PQ wallet without rotation needs no registration (snippet) — [Phemex](https://phemex.com/news/article/bittensor-launches-quantumresistant-wallet-with-postquantum-signatures-and-automatic-key-rotation-102630); [CryptoBriefing](https://cryptobriefing.com/bittensor-quantum-resistant-wallet-signatures/)
- Status conflict. CryptoBriefing says the code was merged into the release-487 dev branch on 27 Oct 2026 while mainnet was still on runtime 486. Other outlets cite a 6 Nov 2026 Opentensor announcement as a "launch" (snippet) — [CryptoBriefing](https://cryptobriefing.com/bittensor-quantum-resistant-wallet-signatures/); [Odaily](https://www.odaily.news/en/newsflash/531693)
- The subtensor releases page shows Runtime 490 (10 Nov) through Runtime 498 ("Latest", 2 Dec), with Runtime 499 proposed on 5 Dec. None of the visible release notes says PQ is enabled on mainnet — [GitHub subtensor releases](https://github.com/opentensor/subtensor/releases)
- PQ work was still being fixed in early Dec 2026. Commits include "fix(pq-wallet): fix Sudo pre-admission check…" (3 Dec), "Merge PR #3388 from RaoFoundation/fix/pq-wallet-audit-runtime" (3 Dec), "revert(pq-wallet): remove RT-3, RT-6, RT-10 changes" (3 Dec), "fix(runtime): remove pre-auth get_dispatch_info and pre_admit_pq checks" (4 Dec) and "sdk: reject post-quantum schemes in verify_message" (4 Dec) — [GitHub subtensor commits](https://github.com/opentensor/subtensor/commits/main)

**DCR (Decred): signature-type agility exists, but no PQ signatures (research-only / none)**
- Version-0 addresses support three signature schemes: ECDSA secp256k1 (preferred), Ed25519 ("not recommended") and Schnorr secp256k1. The README says "new version addresses will be introduced in the future", meaning script versioning is the built-in upgrade path — [dcrd stdaddr README](https://github.com/decred/dcrd/blob/master/txscript/stdaddr/README.md)
- None of the 14 DCPs (0000–0013) concerns quantum or new signature algorithms. The latest, DCP-0013, is "New Max Treasury Expenditure Policy" — [decred/dcps](https://github.com/decred/dcps)
- Release v1.7 (Jan 2022) added post-quantum-secure mixing to StakeShuffle. This protects the privacy of mixed coins, not spending signatures. It was funded through Politeia. This information is from 2022 (snippet) — [Decred news (pt)](https://decred.org/pt/news/2022-01-24-decred-releases-1.7/); [CrowdfundInsider](https://www.crowdfundinsider.com/2022/01/185890-decred-announces-system-improvements-included-quantum-computing-protection-in-v1-7/)
- On 2 Dec 2026, dcrd commits still reworked ECDSA Wycheproof tests ("ecdsa: Rework Wycheproof test infastructure"). The visible titles show no PQ work — [dcrd commits](https://github.com/decred/dcrd/commits/master)

**KAIA: third-party commercial deal only ("roadmap", not a protocol change)**
- On 30 Sep 2026, BTQ Technologies signed a 3-year commercial deal with the Kaia DLT Foundation to deploy its Quantum Secure Stablecoin Network (QSSN) "at Kaia's infrastructure layer", aimed at apps such as LINE NEXT's Unifi Wallet. No production date was disclosed (snippet) — [NCFA Canada](https://ncfacanada.org/btq-kaia-post-quantum-stablecoin-security/); [UseTheBitcoin](https://usethebitcoin.com/news/btq-kaia-qssn-post-quantum-security-unifi-wallet/)
- A May 2026 watchlist page called Kaia Wallet's "quantum-resistant wallet" marketing "unsubstantiated by any deployed PQ primitive". This is a lower-quality source — [LayerQu watchlist](https://layerqu.pages.dev/chains/kaia/)
- The kaia `dev` branch commits (to 3 Dec 2026) show no PQ or signature work — [kaia commits](https://github.com/kaiachain/kaia/commits/dev)

**DASH: analysis only (research-only)**
- A Dash developer doc for GroveDB and the Orchard-based shielded pool classifies each primitive's quantum risk and lists Pedersen value commitments as quantum-vulnerable. It contains no dated migration plan (snippet) — [GroveDB quantum doc](https://dashpay.github.io/grovedb/quantum-cryptography.html)
- The official roadmap (last updated about May 2025) lists Platform v3.0 (smart-contract VM) and v4.0 (IBC) for 2026, with no PQ milestones (snippet) — [Dash roadmap](https://www.dash.org/roadmap)

**DGB (DigiByte): none found (community talk only)**
- An r/Digibyte thread suggests a future DigiByte Improvement Proposal for Dilithium signatures with a coordinated hard fork. This is community discussion, not a plan. The link is a mirror of the Reddit thread — [r/Digibyte mirror](https://axebps-redlib.hf.space/r/Digibyte/comments/1jgpc7b/post_quantum_cryptography)
- A MEXC price-prediction piece says a quantum-proof upgrade is on the "longer-term roadmap", with no date or developer source. Treat it as unreliable — [MEXC](https://www.mexc.com/news/998825)
- The develop-branch commit titles to Oct 2026 show nothing quantum-related — [DigiByte commits](https://github.com/DigiByte-Core/digibyte/commits/develop)

**RVN, XEC, SC, BERA, S, A: none found**
- XEC: searches found no eCash PQ roadmap. The 4 Dec 2026 Bitcoin ABC commits ("[ecash-lib] Fail closed when signature verify has no WASM backend") are classical signature hardening — [bitcoin-abc commits](https://github.com/Bitcoin-ABC/bitcoin-abc/commits/master)
- A (Vaulta): no source found on PQ plans — see the search note in Gaps.
- RVN, SC, BERA and S: none of my searches surfaced a PQ announcement. Their recent commit titles (cited under Q3) contain nothing PQ-related.

**ZEN (Horizen): PQ does not apply at the chain level**
- ZEN is now an ERC-20 token on Base, and since Nov 2026 the Horizen L3 is shut down (see Q3). Its signature security is whatever Base/Ethereum provides. Ethereum's PQ status is "roadmap" in known_pq.json — [The Block](https://www.theblock.co/news/ecosystems/2025-07-24-horizen-zen-base-appchain-364064); [Coinranking](https://coinranking.com/news/horizen-shuts-down-l3-november-5-ecosystem-moves-base)

### Inferences
- Suggested `known_pq.json` statuses:
  - bittensor = "testnet". Use "live" only after the runtime containing the PQ pallet is confirmed on Finney mainnet. Fields: lattice true, hash_based false, agility true (key rotation).
  - decred = "research-only/none". Mark agility as partial: multiple signature types and versioned addresses, but no PQ scheme.
  - kaia = "roadmap (third-party)".
  - The other nine = "none".
- TAO is the only coin here that would score meaningfully on criterion 1. The many "fix(pq-wallet)…audit" commits in Dec 2026 suggest it is still stabilising.
- Decred's design (on-chain stakeholder votes on consensus changes, multiple signature types, versioned scripts) makes adding a PQ scheme procedurally easier than in Bitcoin forks. That is a governance advantage, not a deployed feature.

### Gaps
- I could not confirm whether the Bittensor PQ pallet is live on mainnet. CryptoBriefing was blocked, and the GitHub release notes don't say. The next check is the Finney runtime spec version on Taostats/Polkadot.js, or the Opentensor blog.
- I could not read the Dash GroveDB quantum doc in full (host blocked).
- Vaulta/Antelope: I found nothing on PQ plans. A search of Vaulta's own docs or forum is needed to rule it out.
- I found no primary-source Decred forum or Politeia discussion of PQ signatures from 2024–2026. The common claim that "Decred has long discussed PQ agility" is supported here only by the multiple-signature-type design and 2022 PQ mixing.

## Q2. Supply cap and supply policy

### Takeaway
Seven coins have a hard cap with Bitcoin-like declining issuance:
- DCR: 21M, about 82–84% issued
- DGB: 21B, about 88%
- RVN: 21B, halved Jan 2026
- XEC: 21T, about 95%
- DASH: about 18.92M, about 68%
- TAO: 21M, first halving expected Dec 2025
- ZEN: 21M, now an ERC-20 with vesting DAO/foundation allocations
- A (Vaulta) also has a 2.1B cap, adopted when EOS moved off its inflationary model.

SC has no cap by design. KAIA, BERA and S are inflationary, though each cut or reformed emissions in 2026. Sonic also had a supply-accounting scandal: an audit found 4.70B S on-chain against 3.175B announced.

### Cited Findings
**Hard-capped**
- DASH: max about 18,921,005 (CMC: 18.9M; Blockchain.com: 18,920,000). The block reward falls 7.14% every 210,240 blocks (about yearly). Circulating is about 12.78–12.79M, roughly 68% of max — [Coinpaper](https://coinpaper.com/15727/dash-halving-dates); [Blockchain.com](https://www.blockchain.com/explorer/assets/dash); [CoinMarketCap](https://coinmarketcap.com/currencies/dash/)
- DCR: 21M cap. Circulating was about 17.2–17.5M in mid-2026 (82–84%).
  - Subsidy split since DCP-0012: 1% PoW / 89% PoS / 10% treasury — [decred/dcps](https://github.com/decred/dcps); [securities.io](https://www.securities.io/investing-in-decred-dcr-all-you-need-to-know/)
  - Net supply growth was about 0.83% per 90 days in a June 2026 third-party analysis. The subsidy shrinks by a factor of 100/101 every 6,144 blocks — [DEV analysis](https://dev.to/mrnasdog/dcr-inflation-analysis-june-2026-supply-growing-projected-to-keep-growing-2gab); [CoinDesk](https://www.coindesk.com/price/decred/)
  - 2026 policy changes: a treasury consensus change activated on 8 Feb 2026 (block 1,052,416), raising the maximum treasury spend rate; DCP-0013 set a monthly spending cap tied to reserves (reported as 4%) — [Bankless Times](https://www.banklesstimes.com/articles/2026/02/10/decred-price-extends-breakout-as-treasury-upgrade-activates/); [KuCoin](https://www.kucoin.com/news/flash/decred-dcr-price-surges-40-amid-treasury-spending-cap-approval)
  - One aggregator's figure of about 13.5% annual inflation conflicts with the above and looks wrong — [CoinStats](https://coinstats.app/ai/a/fundamental-analysis-decred)
- DGB: 21B cap. Circulating was 18,454,125,225 on 2026-09-02 (about 87.9%). Full issuance is expected around 2035 (one source) — [altFINS](https://altfins.com/crypto-screener/dgb-digibyte); [MEXC tokenomics](https://www.mexc.com/price/digibyte/tokenomics)
  - DigiDollar (activated on 17 Jul 2026 at block 23,869,440, per most sources) locks DGB in vaults as collateral. About 196M DGB was locked in about 580 vaults by late Oct 2026 — [Stablecoin Insider](https://stablecoininsider.org/digidollar-first-native-utxo-stablecoin/); [Publish0x](https://www.publish0x.com/defiant-pathfinder/thaw-day-nears-digibyte-prepares-its-first-major-digidollar-xwrooex)
- RVN: 21B cap. The second halving happened on 15 Jan 2026 at block 4,200,000, cutting the reward from 2,500 to 1,250 RVN and daily issuance from about 3.6M to 1.8M RVN. The next halving is around 2030 (625 RVN) — [Coinpaper](https://coinpaper.com/15735/ravencoin-halving-dates); [MEXC news](https://www.mexc.com/news/1023760)
- XEC: 21T cap (a 1,000,000:1 redenomination of Bitcoin's 21M). Circulating is about 20.04–20.11T (about 95%). The next halving is estimated at April 2028 — [Blockchain.com](https://www.blockchain.com/explorer/assets/xec); [TokenRadar](https://tokenradar.ai/tokens/ecash/tokenomics); [bitcoinabc.org](https://bitcoinabc.org/ecash)
- TAO: 21M cap with Bitcoin-like halvings. The first halving was expected around 14 Dec 2025, triggered when 10.5M TAO had been issued, cutting emission from about 7,200 to 3,600 TAO/day. The next is around 2029 (1,800/day) — [The Block](https://www.theblock.co/news/ecosystems/2025-12-07-bittensors-halving-tao-price-381638); [Crypto.com](https://crypto.com/en/market-updates/bittensor-halving-all-you-need-to-know); [Grayscale](https://research.grayscale.com/reports/bittensor-on-the-eve-of-the-first-halving-research)
- ZEN: still capped at 21M after the Base migration (Jul 2025).
  - Circulating supply rose from 16M to 17.25M at migration: 750k ZEN went to the DAO and 500k to the Foundation — [Horizen blog](https://blog.horizen.io/get-ready-for-zen-s-big-move-to-base); [crypto.news](https://crypto.news/horizen-zen-token-base-launch-privacy-appchain-2025/)
  - The DAO allocation vests over 48 months — [Blockworks filing](https://blockworks.com/token-transparency/filing/horizen/8a6c87ba-3995-4cfb-a3d0-2daef84cd1b4)
  - Data providers showed about 18.2–18.5M circulating in mid/late 2026 (about 87%) — [Phantom](https://phantom.com/tokens/base/0xf43eb8de897fbc7f2502483b2bef7bb9ea179229); [CoinMarketCap](https://coinmarketcap.com/currencies/horizen/)
- A (Vaulta): fixed 2.1B cap with a 4-year halving cycle, replacing EOS's inflationary model. Circulating is about 1.56–1.68B (about 74–80%) — [CoinDesk](https://www.coindesk.com/price/vaulta); [CoinPaprika](https://coinpaprika.com/de/coin/a-vaulta); [CoinGecko](https://www.coingecko.com/en/coins/vaulta) (snippet)

**Uncapped / inflationary**
- SC: "The total supply of Siacoins (SC) is unlimited; there will never be a cap."
  - The v2 hard fork activated on 6 Jun 2025 at block 526,000, followed by the "Final Cut" fork about 6 months later — [Sia docs: total supply](https://docs.sia.tech/miscellaneous/siacoin-total-supply); [Sia hardforks](https://sia.tech/learn/hardforks)
  - A permanent 30,000 SC/block tail reward is cited only by an aggregator — [Yellow](https://yellow.com/asset/sc)
  - Circulating figures conflict: about 49.8B (Messari) versus about 56B (other sources) — [Messari](https://messari.io/asset/siacoin)
- KAIA: no cap. Fixed per-block minting gives about 4.87–5.2% a year (9.6 KAIA/block cited).
  - The 2026 "PGT" reform (GP-21) replaces Proposal Reward with Contribution Reward and burns unearned rewards. The first two burn rounds totalled 4,905,146 KAIA — [Kaia gov forum GP-21](https://govforum.kaia.io/t/gp-21-kaia-tokenomics-reform-ending-proposal-reward-pr-and-introducing-contribution-reward-cr-english/1451); [Kaia blog PGT Part 3](https://blog.kaia.io/pgt-part-3-shape-the-future-of-kaia-with-gp-21-performance-based-tokenomics/)
  - An independent July 2026 analysis estimated about 0.2M KAIA of fee burn against about 74.6M minted over 90 days — [DEV analysis](https://dev.to/mrnasdog/kaia-inflation-analysis-july-2026-a-fixed-mint-the-burn-cant-catch-145b)
- BERA: no cap. Proof-of-Liquidity emits BGT (redeemable 1:1 for BERA).
  - On 16 Jan 2026, Bera Labs proposed cutting BGT inflation from about 8% (10% target) to 5%, with further cuts toward Ethereum-like levels in 2026–2027 — [KuCoin](https://www.kucoin.com/news/flash/berachain-proposes-reducing-bgt-annual-inflation-rate-from-8-to-5)
  - A later headline reports BGT inflation was cut 46% — [KuCoin](https://www.kucoin.com/news/flash/berachain-cuts-bgt-inflation-by-46-in-major-fiscal-reform)
- S (Sonic): no hard cap. The original design had a 1.75%/yr target inflation plus 1.5% of initial supply per year for 6 years for operations — [MEXC tokenomics](https://www.mexc.com/en-PH/price/S/tokenomics)
  - In late June 2026, after a leadership overhaul, Sonic suspended the annual additional issuance and said it was working to halt S inflation — [forklog](https://forklog.com/en/sonic-pledges-to-restore-investor-confidence-following-management-overhaul/); [crypto.news](https://crypto.news/andre-cronje-leaves-sonic-board-as-token-slump-sparks-overhaul/)
  - A Ledgity audit published on 20 Nov 2026 counted 4,701,361,519 S on-chain, 48% above the 3.175B launch figure. Sonic attributes most of the gap to 1:1 FTM conversions (2.631B from Opera and 1.331B from FTM on Ethereum) and says the gap is still under investigation.
  - Planned fixes: burn 91.7M unallocated airdrop S on 15 Dec 2026, and remove the manual mint function from the SFC contract — [KuCoin](https://www.kucoin.com/news/flash/sonic-audit-reveals-s-token-supply-48-higher-than-announced-3-175-billion); [CoinStats](https://coinstats.app/news/50cc17e41ff747d96d5b857c8b7656f0c307c89a9ff229fe68bd3aa1f806affe_Sonics-Supply-Audit-Puts-S-at-470-Billion-48-Above-the-3175-Billion-Launch-Figure/)

### Inferences
- For criterion 2, the best fits are DCR, DGB, RVN, XEC, DASH and TAO (pure PoW/PoS halving-style caps), then ZEN and A.
  - TAO has the most remaining issuance: roughly half of the 21M is still to be emitted after the first halving.
  - SC, KAIA, BERA and S fail criterion 2.
- Supply data for S should be treated as unreliable until Sonic's own corrected supply statement is published.

### Gaps
- I could not confirm from a primary source that TAO's first halving executed in Dec 2025. All results were pre-event, so check Taostats.
- I found no primary Sia emission schedule. The 30k tail emission comes only from an aggregator.
- I did not confirm whether the 15 Dec 2026 Sonic burn will execute, since it is a future date.
- I found no Berachain governance record confirming the exact current BGT rate.

## Q3. Activity (GitHub in the last 90 days, after 2026-09-06) plus other signals and community sentiment

### Takeaway
GitHub activity within 90 days is confirmed for DASH, DCR, DGB, XEC, SC, TAO, KAIA, BERA and S (most up to 1–4 Dec 2026) and for the ZEN org (now docs and Vela only).

Two coins fail the GitHub test:
- RVN: last commit on develop was 18 Aug 2026.
- A (Vaulta): AntelopeIO/spring was last committed on 12 Nov 2025, and the last stable release was v1.2.2 in Aug 2025 per a third party.

Sentiment is clearly negative for S (founder exit, -97%, supply audit), BERA (refund-deal controversy, price collapse), ZEN (L3 shut down after 11 months) and TAO (Covenant AI exit, "decentralization theatre"). TAO still has the deepest development. DCR and DGB had 2026 protocol milestones.

### Cited Findings

**DASH**
- GitHub: dashpay/dash `develop`, 3 commits on 4 Dec 2026 (bitcoin backports, e.g. "Merge dashpay/dash#8285") → **active** — [commits](https://github.com/dashpay/dash/commits/develop)
- Signals:
  - Dash Platform went live on mainnet in Sep 2024 — [securities.io](https://www.securities.io/fi/investing-in-dash-everything-you-need-to-know/)
  - 2026 work focuses on Orchard ZK shielded transfers, tokenized assets and the 4.2 release. The CTO presented an "Evolution 2026/2027 Roadmap" at DashCon — [mpost](https://mpost.io/dash-advances-privacy-roadmap-with-orchard-integration-tor-shielded-transfers-and-tokenized-assets/); [CoinLore news](https://www.coinlore.com/coin/dash/news)
  - THORChain integration is targeted for 2026 (snippet) — [CMC AI](https://coinmarketcap.com/cmc-ai/dash/latest-updates/)
- Sentiment: mixed. Delivery is steady but slow (smart contracts were long delayed). Media flags EU AML rules from July 2027 as a privacy-coin risk — [CoinEdition (DE)](https://coinedition.com/de/dash-preisprognose-2026-evolution-smart-contracts-und-datenschutz-surge-kampf-juli-2027-eu-verbot/)

**DCR (Decred)**
- GitHub: decred/dcrd `master`, latest commits 2 Dec 2026 ("ecdsa: Add wycheproof README.md") and 1 Dec 2026 (blockchain rule tests) → **active** — [commits](https://github.com/decred/dcrd/commits/master)
- Signals:
  - A treasury consensus upgrade activated on 8 Feb 2026 — [Bankless Times](https://www.banklesstimes.com/articles/2026/02/10/decred-price-extends-breakout-as-treasury-upgrade-activates/)
  - DCP-0013 (treasury spending cap) passed with >99% approval (snippet) — [CMC AI mirror](https://vnxbcreuwp.pages.dev/cmc-ai/decred/latest-updates/)
  - The treasury holds about 786k–867k DCR — [CoinStats](https://coinstats.app/ai/a/investment-analysis-decred)
- Sentiment: positive or improving in 2026. DCR jumped about 40% on the treasury-cap approval — [KuCoin](https://www.kucoin.com/news/flash/decred-dcr-price-surges-40-amid-treasury-spending-cap-approval)
- Over half of circulating supply can be locked in staking, which keeps liquidity tight — [Yellow](https://yellow.com/company.com/asset/dcr)

**DGB (DigiByte)**
- GitHub: DigiByte-Core/digibyte `develop`, last commit 7 Oct 2026 (merge of release/v9.26.6rc2) → **active (inside 90 days, but quieter)** — [commits](https://github.com/DigiByte-Core/digibyte/commits/develop)
- Signals:
  - The DigiDollar native UTXO stablecoin activated via BIP9 on 17 Jul 2026 (block 23,869,440), with a "Thaw Day" consensus upgrade around 1 Nov 2026 that required v9.26.6+ — [Stablecoin Insider](https://stablecoininsider.org/digidollar-first-native-utxo-stablecoin/); [Publish0x](https://www.publish0x.com/defiant-pathfinder/thaw-day-nears-digibyte-prepares-its-first-major-digidollar-xwrooex)
  - Conflict: the v9.26.2 release notes word activation as pending — [newreleases.io](https://newreleases.io/project/github/DigiByte-Core/digibyte/release/v9.26.2)
  - About 196M DGB locked in about 580 vaults by late Oct 2026, roughly 1% of supply (see Q2)
- Sentiment: community-driven with no foundation VC. Enthusiasm is mainly in community blogs (Publish0x), and I found little mainstream media coverage. Rate it neutral to mildly positive on the DigiDollar milestone.

**RVN (Ravencoin)**
- GitHub: RavenProject/Ravencoin `develop`, last commit 18 Aug 2026 ("Merge PR #1289… v4p8p0", v4.8.0) → **fails the 90-day test** — [commits](https://github.com/RavenProject/Ravencoin/commits/develop)
- Red flag: the Aug 2026 commits are emergency-style fixes:
  - "Fix the asset transfer qty overflow bug (#1287)"
  - "Reject KAWPOW headers whose declared height differs from the chain height"
  - "Rebuild the chainstate when it is left ahead of the block index"
  - "Wipe the asset databases…"
  
  One blog claims an Aug 2026 consensus exploit (unverified) — [commits](https://github.com/RavenProject/Ravencoin/commits/develop); [OneSafe](https://www.onesafe.io/blog/ravencoin-investment-2026)
- Signals:
  - The second halving happened on 15 Jan 2026 (see Q2)
  - The "Gravity" upgrade planned for Q4 2025 slipped
  - GitHub commits reportedly fell 17% YoY (AI summary) — [CMC AI](https://coinmarketcap.com/cmc-ai/ravencoin/latest-updates/)
- Sentiment: mixed to negative. The community splits between "cypherpunk pride and volatility whiplash"; Ravencoin has no smart contracts, VC or enterprise sales — [LunarCrush](https://lunarcrush.ai/mdx/topic/ravencoin); [OneSafe](https://www.onesafe.io/blog/ravencoin-investment-2026)

**XEC (eCash)**
- GitHub: Bitcoin-ABC/bitcoin-abc `master`, several commits on 4 Dec 2026 (Cashtab staking screen, ecash-lib, electrum) → **active** — [commits](https://github.com/Bitcoin-ABC/bitcoin-abc/commits/master)
- Signals:
  - Staking-rewards pre-consensus via Avalanche activated on 15 Nov 2025
  - A network upgrade on 15 May 2026 (first post-upgrade block 949,200)
  - FIRMA issued fCHF, fEUR and FIRMA USD stablecoins on eCash
  - Staked XEC reached 350B+
  
  All of these come from eCash's own Binance Square posts (self-reported) — [eCash Binance Square](https://www.binance.com/en/square/profile/ecash)
- Sentiment: I found little independent media coverage in 2025–2026. The project leans heavily on self-promotion.

**ZEN (Horizen)**
- GitHub: HorizenOfficial org: `staker` and `staker-services` updated 4 Dec 2026, `horizen-docs` on 17 Nov 2026, `vela` on 11 Nov 2026 → **active org, but no own chain** — [HorizenOfficial](https://github.com/HorizenOfficial)
- Docs commits: "docs: pivot documentation to Vela-only, Base-only site" (28 Oct 2026) and "remove L3 token rows" (16 Nov 2026) — [horizen-docs commits](https://github.com/HorizenOfficial/horizen-docs/commits/main)
- Timeline:
  - The original L1 was retired. ZEN migrated to an ERC-20 on Base on 23 Jul 2025 — [The Block](https://www.theblock.co/news/ecosystems/2025-07-24-horizen-zen-base-appchain-364064)
  - The Horizen 2.0 L3 on Base launched on 9–10 Dec 2025 — [The Block](https://www.theblock.co/news/ecosystems/2025-12-09-privacy-horizen-launches-layer-3-base-mainnet-381846)
  - The L3 was shut down: staking rewards ended on 25 Oct 2026, bridging closed on 4 Nov 2026, and the L3 stopped processing transactions after Base's Denim upgrade on 5 Nov 2026. Stranded ZEN/ETH is to be returned on Base (USDC.e not covered) — [Coinranking](https://coinranking.com/news/horizen-shuts-down-l3-november-5-ecosystem-moves-base); [Bitrue](https://www.bitrue.com/blog/horizen-l3-shutdown-zen-migration); [CMC AI](https://coinmarketcap.com/cmc-ai/horizen/what-is)
  - The product is now Vela, a TEE-based confidential execution layer on Base — [Cointelegraph PR](https://cointelegraph.com/press-releases/horizen-labs-introduces-vela-to-bring-private-execution-to-public-blockchains)
  - ZEN had a Binance monitoring tag in Jan 2024; it was removed in Jul 2024 — [The Block](https://www.theblock.co/news/markets/2024-01-04-binance-monitoring-tag-monero-zcash-270282)
- Sentiment: negative or uncertain. Two pivots in about 16 months (L1 → Base L3 → Base-only), and an L3 that lasted 11 months.

**SC (Siacoin)**
- GitHub: SiaFoundation/core `master`, latest 25 Nov 2026 ("chore: prepare release 0.21.9") → **active** — [commits](https://github.com/SiaFoundation/core/commits/master)
- Signals:
  - The Foundation publishes a monthly "State of Sia" — [State of Sia Apr 2026](https://sia.tech/blog/the-state-of-sia-april-2026)
  - The v2 hard fork (Jun 2025) and Final Cut (Dec 2025) both shipped — [Sia hardforks](https://sia.tech/learn/hardforks)
  - The Sia Storage App (50GB free) debuted around Mar–Apr 2026 (Consensus Miami) — [RootData](https://www.rootdata.com/Projects/detail/Siacoin?k=Mzg%3D)
  - hostd v2.7–v2.9 releases (RHP4 account pools, consensus pruning)
- Sentiment: development is healthy, but the price has been poor (-61.8% over one year per Messari) — [Messari](https://messari.io/asset/siacoin)

**TAO (Bittensor)**
- GitHub: opentensor/subtensor `main`, many commits on 4 Dec 2026 (release-499). Runtimes 490–498 shipped between 10 Nov and 2 Dec 2026 → **very active** — [commits](https://github.com/opentensor/subtensor/commits/main); [releases](https://github.com/opentensor/subtensor/releases)
- Red flag/controversy:
  - In Apr 2026, Covenant AI (subnets 3, 39, 81) left and accused co-founder Jacob Steeves of suspending its emissions and of "decentralization theatre". TAO fell 15–18% — [The Block](https://www.theblock.co/news/ecosystems/2026-04-09-covenant-ai-exits-bittensor-tao-396959); [Cointelegraph](https://cointelegraph.com/news/covenant-ai-leaves-bittensor-decentralization-tao-drops-18)
  - Steeves denied suspending emissions — [The Block](https://theblock.co/post/397028/bittensor-co-founder-denies-suspending-subnet-emissions-after-covenant-ai-exit)
  - Taostats data (16 Apr 2026): 67 of 128 subnets were burning 99%+ of incentives — [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- Sentiment: mixed. Institutional interest is high (Grayscale research), but there are centralisation and subnet-quality concerns.

**KAIA**
- GitHub: kaiachain/kaia `dev`, 3 Dec 2026 ("params: Set Mainnet Permissionless fork block number") → **active** — [commits](https://github.com/kaiachain/kaia/commits/dev)
- Signals:
  - Permissionless validators (min 5M KAIA); stakers had to migrate by 26 Nov 2026 — [crypto.news](https://crypto.news/kaia-asks-stakers-to-migrate-kaia-ahead-of-permissionless-network-upgrade/); [Kaia blog](https://blog.kaia.io/permissionless-kaia-rewriting-the-terms-of-openness/)
  - v2.1.0 MEV auction upgrade on 28 Oct 2026
  - LINE NEXT's Unifi wallet launched on Kaia in Mar 2026 — [UseTheBitcoin](https://usethebitcoin.com/news/btq-kaia-qssn-post-quantum-security-unifi-wallet/)
- Sentiment: negative on price (about $0.026, about -92% from ATH) — [The Block price](https://www.theblock.co/price/kaia); [TradersUnion](https://tradersunion.com/news/cryptocurrency-news/show/878687-kaia-slides-to-0-08/)
- The structural reforms are viewed as neutral-to-positive — [CMC AI](https://coinmarketcap.com/cmc-ai/kaia/latest-updates)

**BERA (Berachain)**
- GitHub: berachain/beacon-kit `main`, 4 Dec 2026 ("Merge PR #3199") → **active** — [commits](https://github.com/berachain/beacon-kit/commits/main)
- Controversy:
  - Reports said Brevan Howard's Nova Digital received an undisclosed one-year $25M refund right in the Series B (window to 6 Feb 2026) — [Unchained](https://unchainedcrypto.com/berachain-documents-show-brevan-howard-offered-25-million-refund-right/)
  - The co-founder called the reports "inaccurate and incomplete" — [Cointelegraph](https://cointelegraph.com/news/berachain-founder-disputes-framing-25m-refund-deal-brevan-howard)
  - BERA was about $1.02 in late 2025, down >90% from its $11 ATH — [forklog](https://forklog.com/en/report-berachain-gave-brevan-howard-an-exclusive-25m-refund-right/)
- Signals: a 2026 "fiscal reform" cut BGT inflation (see Q2)
- Sentiment: negative. Trust in fair insider treatment was damaged.

**S (Sonic)**
- GitHub: 0xsoniclabs/sonic `main`, 4 Dec 2026 ("Reject eth_simulateV1 inputs that wrap silently") → **active** — [commits](https://github.com/0xsoniclabs/sonic/commits/main)
  - Note: 3–4 Dec 2026 commits implement an account "freeze registry" ("Exempt the network initializer and the history storage from the account freeze"). The purpose isn't stated in the titles.
- Red flags:
  - In Jun 2026, Andre Cronje, Michael Kong and David Richardson resigned from the board. A new CEO (Matt Visser) took over, with S down about 97% from its Jan 2025 peak (about $0.03) — [The Block](https://www.theblock.co/news/ecosystems/2026-06-20-andre-cronje-two-others-resign-from-sonic-labs-board-as-s-token-trades-97-below-its-peak-405450)
  - The Nov 2026 supply audit found 48% more S than announced (see Q2)
- Sentiment: clearly negative. Sonic Labs itself acknowledged that "community sentiment [has] deteriorated" — [Cointelegraph](https://cointelegraph.com/news/s-token-drops-5-as-3-former-execs-resign-from-sonic-labs-board)

**A (Vaulta)**
- GitHub: AntelopeIO/spring `main`, last commit 12 Nov 2025 ("Update LICENSE"), with substantive commits ending 4 Sep 2025 → **fails the 90-day test on this repo**. github.com/vaulta-foundation returns 404 — [commits](https://github.com/AntelopeIO/spring/commits/main)
  - A community fork claims upstream has shipped no stable release since v1.2.2 (Aug 2025). Spring 2.0 exists only as developer previews (low-quality source) — [eosrio fork mirror](https://skwrus.duckdns.org/eosrio/spring); [releases](https://github.com/AntelopeIO/spring/releases)
- Signals:
  - Rebranded from EOS in 2025 to "Web3 banking" — [The Block](https://www.theblock.co/amp/post/346940/eos-rebrands-to-vaulta-amid-pivot-to-web3-banking-plans-to-launch-new-token)
  - The Omnitrove treasury platform was promised for early 2026; I found no launch confirmation — [crypto.news](https://crypto.news/vaulta-expands-web3-banking-vision-with-omnitrove-launch/)
  - Market-cap rank in the low-to-mid 200s in early 2026, with a "modest" DeFi footprint — [Yellow](https://yellow.com/de/asset/a)
- Sentiment: weak or uncertain. The brand pivot hasn't yet shown delivered products.

### Inferences
- Activity ranking on code plus delivery:
  - TAO ≫ DCR ≈ DASH ≈ XEC ≈ SC ≈ KAIA ≈ BERA ≈ S > DGB (Oct)
  - ZEN: org active, chain gone
  - RVN and A: stale
- Vaulta may develop in a repo I didn't find (e.g. a new org). The pipeline's `s4` step should not label it "inactive" without checking the GitHub org list.
- ZEN should arguably be dropped from the L1 list: it no longer has its own chain (ERC-20 on Base).

### Gaps
- I found no per-chain Electric Capital developer numbers for these 12 coins. The search returned only Ethereum, Solana and Bitcoin aggregates, and developerreport.com wasn't checked — [Blockworks](https://www.blockworks.com/news/web3-developers-on-the-rise)
- I found no active-address, TVL or transaction figures for most coins: CoinGecko and DefiLlama were not reachable.
- The current Binance monitoring-tag status for these coins in 2026 is unverified (Binance announcements and API were blocked). Only 2024 data was found.
- I did not check Ravencoin branches other than `develop` (master or release branches may have newer commits).

## Q4. Coverage check: other L1/native-chain coins on Binance spot not in the user's list

### Takeaway
I could not get the authoritative Binance spot pair list: api.binance.com and CoinGecko were blocked. Two L1s confirmed listed on Binance spot in 2026 are missing from the list: HYPE (Hyperliquid, 24 Sep 2026) and MON (Monad, 2 Dec 2026). Monad has a notable PQ signal and is profiled below. Naoris (a PQ L1) is on Binance Alpha and Futures only, not spot.

### Cited Findings
- HYPE (Hyperliquid L1) spot listing went live on 24 Sep 2026 with HYPE/USDT, HYPE/USDC and HYPE/TRY pairs — [Pluang](https://pluang.com/en/news-feed/token-hyperliquid-hype-terdaftar-di-binance-untuk-perdagangan-spot)
  - No Hyperliquid PQ roadmap was found. The only link is a third-party "qONE" token issued on Hyperliquid — [BlockEden](https://blockeden.xyz/blog/2026/03/10/nist-post-quantum-cryptography-blockchain-migration/)
- MON (Monad L1) was listed on Binance spot on 2 Dec 2026 across 3 pairs, with a Seed Tag and 850M MON reserved for marketing — [COINOTAG](https://en.coinotag.com/binance-lists-monad-850-million-mon-marketing-allocation); [crypto.news](https://crypto.news/binance-to-list-monad-with-850-million-mon-set-aside-for-marketing/)
- **Monad profile:**
  - PQ:
    - The Aug 2026 ecosystem update calls a post-quantum account-authentication upgrade "the first step in Monad's post-quantum roadmap" (snippet) — [Monad blog](https://monad.xyz/blog/monad-ecosystem-highlights-august-2026)
    - A draft proposal would let accounts rotate authentication keys, including to PQ schemes, without changing address — [Cryip](https://cryip.co/monad-proposes-wallet-upgrade-for-key-recovery-and-quantum-security); [CryptoBriefing](https://cryptobriefing.com/monad-quantum-security-institutional-privacy/)
    - Status: **roadmap/proposal**. No algorithm named in the sources I could read.
  - Supply:
    - 100B initial supply; 50.6% locked at launch (Nov 2025), with full unlock by about Q4 2029 — [The Block](https://www.theblock.co/news/ecosystems/2025-11-24-monad-mainnet-launches-380094); [Monad tokenomics](https://monad.xyz/blog/mon-tokenomics-overview)
    - Official issuance is about 2B MON/yr (2%), with base-fee burn, so there is **no hard cap**. A Jun 2026 third-party analysis claims validator rewards were set to 0% at launch (conflict) — [DEV analysis](https://dev.to/mrnasdog/mon-inflation-analysis-june-2026-year-one-release-the-big-locks-still-sealed-2k7a)
  - Activity: mainnet since 24 Nov 2025, and the Foundation publishes monthly ecosystem updates. I could not fetch its GitHub (category-labs) in this run.
- Naoris (NAORIS) launched a "post-quantum L1" mainnet in early Apr 2026 — [The Quantum Insider](https://thequantuminsider.com/2026/04/01/naoris-protocol-launches-mainnet-introducing-post-quantum-layer-1-blockchain/)
  - On Binance it is only on Alpha and Futures (from 31 Jul 2025). Binance notes that Alpha tokens "are not listed on the Binance Exchange", so it is **not spot** — [Binance announcement](https://www.binance.com/en/support/articles/5283c247c18640228013647ae95333a4)
- QRL: I found no Binance listing; only user posts on Binance Square mention it — [Binance Square #qrl](https://www.binance.com/ar/square/hashtag/qrl)
- In 2026, Binance listed only 26 new spot tokens through 23 Oct. L1/L2/infrastructure projects made up 8 of 42 spot removals through 11 Aug 2026 (snippet; the article was blocked) — [Toobit](https://www.toobit.com/en-US/news/binance-accelerates-token-delistings-in-2026)
- Context for coins already in the list (not to be re-researched): BNB Chain announced a PQ testnet within 4–8 weeks of 3 Dec 2026 — [cryptonews.net](https://cryptonews.net/news/blockchain/33852844/)
- Sui ML-DSA-65 went active on testnet on 26 Nov 2026, with mainnet in Q1 2027 — [TokenPost](https://www.tokenpost.com/news/technology/67933)

### Inferences
- **Candidate list (UNVERIFIED, from prior knowledge; confirm with the pipeline's `s2` step or Binance exchangeInfo before use).** These L1/native-chain coins likely trade spot on Binance and are not in the user's list:
  - RUNE (THORChain)
  - INJ is already in the list
  - IOTX (IoTeX)
  - CHZ (Chiliz Chain)
  - RON (Ronin)
  - AXL (Axelar)
  - OSMO (Osmosis)
  - NTRN (Neutron)
  - DYM (Dymension)
  - SAGA
  - INIT (Initia)
  - MOVE (Movement)
  - BB (BounceBit)
  - OM (MANTRA)
  - G (Gravity)
  - VANRY (Vanar)
  - ELF (aelf)
  - WAN (Wanchain)
  - SYS (Syscoin)
  - WAXP (WAX)
  - ENJ (Enjin Blockchain)
  - CHR (Chromia)
  - POLYX (Polymesh)
  - XNO (Nano)
  - LUNA and LUNC (Terra)
  - STX (Stacks, a Bitcoin L2 often classed as L1)
  - SOMI (Somnia)
  - XPL (Plasma)
  - 0G
  - KITE
  - HYPE (confirmed above)
  - MON (confirmed above)
  
  Several of these may have been delisted in 2026.
- Among the confirmed missing L1s, only MON has a notable 2025–2026 PQ signal (roadmap with same-address key rotation). It fails criterion 2 (no cap, large unlocks).
- I found no PQ signal for HYPE, Injective or Stacks — [search summary source](https://cryip.co/monad-proposes-wallet-upgrade-for-key-recovery-and-quantum-security)

### Gaps
- The authoritative Binance spot list was not obtainable: api.binance.com, data-api.binance.vision and CoinGecko all returned 403 or DNS failure. The pipeline's own `s2` step (CoinGecko tickers) is the right tool for this.
- I didn't check, coin by coin, whether the candidates above have PQ announcements. Only Monad, HYPE, Injective, Stacks, Naoris and QRL were searched.
- Monad's PQ algorithm choice and GitHub activity date were not verified (monad.xyz blocked; GitHub org not fetched).
