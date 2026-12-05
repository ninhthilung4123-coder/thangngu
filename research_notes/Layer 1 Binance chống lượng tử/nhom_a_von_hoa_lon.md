# Nhóm A: 13 Layer-1 vốn hóa lớn (BTC, ETH, BNB, SOL, XRP, ADA, TRX, TON, AVAX, DOT, LTC, BCH, DOGE): chống lượng tử, nguồn cung, hoạt động (as of 2026-12-05)

Phương pháp: WebSearch + WebFetch (GitHub commit pages fetched as web pages, BCHN GitLab Atom feed). api.coingecko.com và coinmarketcap.com bị chặn trong phiên này (proxy/DNS), nên số liệu nguồn cung lấy từ tài liệu dự án và các bài báo/tracker có ngày rõ ràng. Mỗi con số đều ghi ngày của ảnh chụp.

Classification used (per assignment): live (mainnet) / testnet / roadmap (official plan only) / research-only (papers, forum posts, draft BIPs/EIPs/CIPs not accepted) / none found.

## 1. Post-quantum readiness per coin (status + algorithm + date + source)

### Takeaway
None of the 13 has protocol-level PQ signatures live on mainnet. The furthest along are TRON (PQ signatures on Nile **testnet** since 2–3 Jul 2026, Falcon/FN-DSA-512 and/or ML-DSA-44), Bitcoin Cash (opt-in script-level "Quantumroot" vaults on mainnet since the May 2026 upgrade, plus CHIP-2026-06 for native PQ/hybrid signatures; its Nov-15-2026 lock-in result is unconfirmed), and Solana (opt-in app-level Winternitz Vault, which had a checksum bug; Falcon is implemented in clients but not activated). ETH and XRP have official dated roadmaps (≈2029 and 2028). BTC, BNB, ADA, AVAX and DOT are at research/draft-proposal stage. For TON, LTC and DOGE I found no official PQ plan.

Summary table (details and sources below):

| Coin | PQ status | Algorithm(s) | Key date | Crypto-agility |
|---|---|---|---|---|
| BTC | research-only (draft BIP, not activated) | BIP-360 P2MR (script-path only; PQ opcodes in later BIPs) | merged as draft 13 Feb 2026 | No; needs soft fork + migration |
| ETH | roadmap (official) | leanXMSS / hash-based for validators; ML-DSA/SLH-DSA/Falcon-type via precompiles + AA | EF PQ team Jan 2026; target ≈2029 | Yes (planned via EIP-8141 native AA) |
| BNB | research-only (PoC report) | ML-DSA-44 tx sigs + pqSTARK vote aggregation | report 14 May 2026 | backward-compatible in test; not deployed |
| SOL | live only as opt-in app vault; protocol = research | Winternitz (vault); Falcon-512 (in Anza & Firedancer repos, not active) | vault Jan 2025; Foundation post 27 Apr 2026; bug fix 14 Nov 2026 | No protocol-level swap yet |
| XRP | roadmap (official, 4 phases) | NIST PQ candidates on devnet H2 2026 | roadmap 20 Apr 2026; full by 2028 | Needs amendment |
| ADA | research-only (CIPs in review) | CIP-0197 (ZK-proof wallet protection); Plutus PQ-verify proposal; IOR research | review Aug 2026 | Partial (Plutus scripts) |
| TRX | testnet | FN-DSA-512 (Falcon) and/or ML-DSA-44 (reports conflict) | Nile activation 2–3 Jul 2026; build v4.8.2.3-PQ1 by Oct 2026 | Mainnet needs governance proposal |
| TON | none found | — (Ed25519 only) | — | — |
| AVAX | research-only (community ACP idea) | AIP-QR-001 staged transition | CEO: no immediate changes (Oct 2026) | Subnets/custom VMs could, none do |
| DOT | research-only / roadmap (W3F research) | hybrid ed25519/sr25519 + ML-DSA / Falcon (draft RFC) | forum roadmap + draft RFC (undated) | Hybrid accounts proposed |
| LTC | none found (marketing claim walked back) | MWEB claim disputed | Nov 2025 claim; Jun 2026 retraction | No |
| BCH | live (opt-in script vault) + native CHIP pending | Quantumroot vaults; CHIP-2026-06 PQ/hybrid sigs | vaults since May 2026; chipnet verifier 14 Aug 2026; lock-in 15 Nov 2026 (result unknown); activation target 15 May 2027 | Script-level agility via VM |
| DOGE | none found | — | — | No |

### Cited Findings

**BTC (Bitcoin)**
- BIP-360 (Pay-to-Merkle-Root, P2MR) was merged into the BIP repository as a **draft** on 13 Feb 2026; it is a formal listing, not an activated upgrade. — [Cointelegraph](https://cointelegraph.com/news/bitcoin-s-quantum-upgrade-path-what-bip-360-changes-and-what-it-does-not); [Bitcoin Magazine](https://bitcoinmagazine.com/news/bitcoin-advances-toward-quantum-resistance)
- P2MR is Taproot-like but removes key-path spending so all spends go via script paths (reduces EC public-key exposure); proposed as a soft fork, SegWit v2, bc1z addresses. It does not itself add a PQ signature algorithm; co-author Hunter Beast calls it "a first step". — [Cointelegraph](https://cointelegraph.com/features/bitcoin-s-quantum-upgrade-path-what-bip-360-changes-and-what-it-does-not); [StarkWare blog](https://starkware.co/blog/bitcoins-quantum-proposal-features-starkware-co-author/)
- BTQ Technologies (third party, not Bitcoin Core) released "Bitcoin Quantum testnet v0.3.0" in Mar 2026 implementing BIP-360. This is a separate testnet, not Bitcoin's testnet. — [Bitcoin Magazine](https://bitcoinmagazine.com/news/bitcoin-advances-toward-quantum-resistance)
- BIP-361 (Jameson Lopp + 5 co-authors, Apr 2026), "Post Quantum Migration and Legacy Signature Sunset": phase A blocks sends to legacy addresses ~3 years after activation; phase B **freezes** coins still in vulnerable addresses ~5 years after; phase C allows ZK-proof recovery for seed holders. Critics call it "confiscation"; Lopp said it is not in a position to be adopted. — [Cointelegraph](https://cointelegraph.com/news/bitcoin-devs-and-researchers-propose-freezing-quantum-vulnerable-coins-bip-361); [Decrypt](https://decrypt.co/364450?amp=1); [bitcoindev mailing list](https://groups.google.com/g/bitcoindev/c/uEaf4bj07rE)
- Correction to known_pq.json: it says BIP-360 "đã vào kho đề xuất 2/2026, chưa kích hoạt" and status "roadmap". Under this assignment's taxonomy a draft BIP with no activation plan is **research-only**. I found no coverage newer than Apr 2026 on BIP-360/361 status.

**ETH (Ethereum)**
- The Ethereum Foundation formed a dedicated Post-Quantum Security team in Jan 2026; work is tracked at pq.ethereum.org. Execution-layer roadmap: PQ signature precompiles → PQ transactions → PQ signature aggregation; consensus-layer: leanVM → PQ blobs. — [pq.ethereum.org](https://pq.ethereum.org/); [Cointelegraph](https://cointelegraph.com/news/ethereum-foundation-post-quantum-security-team)
- Account abstraction via **EIP-8141** (considered for the Hegotá fork, H2 2026) is the route that lets users switch to quantum-safe signatures without one protocol-wide switch. Ethereum builds on NIST's Aug 2024 standards (ML-KEM, ML-DSA, SLH-DSA). — [ethereum.org future-proofing](https://ethereum.org/roadmap/future-proofing/); [ethereum.org quantum resistance](https://ethereum.org/roadmap/security/quantum-resistance/)
- Core PQ infrastructure targeted around **2029**; these are planning targets, not commitments; Lean Ethereum/Minimmit have no fork assignment yet. As of Apr 2026, 10+ client teams (Lighthouse, Grandine, Zeam, Ream, PierTwo…) are doing PQ interop testing. — [ethereum.org](https://ethereum.org/roadmap/future-proofing/); [Galaxy Research](https://www.galaxy.com/insights/research/ethereum-strawmap-roadmap-l1-scaling-analysis)
- Hash-based (leanXMSS-style) signatures for validators are part of Lean Ethereum (consistent with known_pq.json). I did not independently confirm whether EIP-8141 was actually included in Hegotá or Hegotá's mainnet date. — [Forklog](https://forklog.com/en/lean-ethereum-what-buterins-strawmap-promises/?hl=en-gb)

**BNB (BNB Chain / BSC)**
- 14 May 2026: BNB Chain published a PQC migration research report. It tested **ML-DSA-44** transaction signatures and **pqSTARK** for consensus vote aggregation. Signatures grew 65 B → 2,420 B and native-transfer TPS fell ~40% (≈4,973 → ≈2,997). Backward compatibility was kept, but network and data scaling must be solved before production. This is a **PoC/research**, not a deployment. — [BNB Chain blog](https://www.bnbchain.org/en/blog/bsc-post-quantum-cryptography-migration-report); [CryptoSlate PR](https://cryptoslate.com/press-releases/bnb-chain-publishes-research-report-exploring-post-quantum-cryptography-migration-path-for-bsc/); [Forklog](https://forklog.com/en/news/bnb-chain-team-sacrifices-speed-for-quantum-resilience)

**SOL (Solana)**
- Solana Foundation post (27 Apr 2026): Anza and Firedancer have each implemented an initial **Falcon** version in their repos. Three phases: (1) research Falcon/alternatives, (2) PQ for new wallets if the threat becomes immediate, (3) migrate existing wallets. **No immediate protocol changes** planned. — [Solana Foundation](https://solana.com/news/quantum-readiness); [Cointelegraph](https://cointelegraph.com/news/solana-introduces-post-quantum-solution-falcon-on-two-validator-clients)
- Blueshift's **Winternitz Vault** (hash-based one-time signatures) has been live for 2+ years as an **optional app-level add-on**, not a protocol upgrade. — [Solana Foundation](https://solana.com/news/quantum-readiness); [Decrypt (Jan 2025)](https://decrypt.co/299511/solana-quantum-resistant-what-mean?amp=1)
- **Bug**: solana-winternitz v0.1.0 and v0.1.1 omit the Winternitz checksum, so a published signature can be reworked into a valid signature on another message. Fixed versions 0.2.0/0.3.0 (14 Nov 2026) use target-sum Winternitz (DKKW25), are not compatible with 0.1.x, and are **unaudited**. A Solana Foundation researcher released "winternitz-shield" (reported ~1 Dec 2026). — [Solana Compass](https://solanacompass.com/news/winternitz-shield-solana-foundation-researcher-releases-tool-for-the-missing-checksum-in-solana-winternitz-v01); [winterwallet README](https://raw.githubusercontent.com/blueshift-gg/winterwallet/master/README.md)
- Correction to known_pq.json: "live" applies only to the opt-in app-level vault. Protocol-level PQ (Falcon) is research/implementation-in-progress, not active on mainnet.

**XRP (XRP Ledger)**
- Ripple published a 4-phase plan on 20 Apr 2026: Phase 1 PQ recovery / Q-Day contingency; Phase 2 risk assessment and NIST-algorithm testing (H1 2026; Project Eleven collaborating on validator testing and a custody-wallet prototype); Phase 3 candidate PQ signatures alongside ECC on **devnets in H2 2026**; Phase 4 full native PQ signatures **by 2028**, likely via amendment + validator vote. — [Ripple Insights](https://ripple.com/insights/post-quantum-readiness-on-the-xrp-ledger/); [The Block](https://www.theblock.co/news/business/2026-04-20-ripple-races-to-make-xrp-ledger-quantum-ready-as-computing-threat-turns-credible-398105); [Decrypt](https://decrypt.co/364897/quantum-threat-bitcoin-crypto-how-xrp-ledger-preparing)
- I did not find which specific algorithm (ML-DSA vs Falcon vs SLH-DSA) Ripple selected, or confirmation that the H2 2026 devnet happened.

**ADA (Cardano)**
- Feb 2026: Hoskinson outlined a gradual approach. He warned PQ algorithms are 5–10x slower and larger, and that a premature switch could slow Cardano ~10x without hardware acceleration. He proposed a separate proof chain with Mithril certificates plus PQ signatures. — [CryptoSlate](https://cryptoslate.com/cardano-founder-outlines-post-quantum-security-strategy-amid-microsoft-chip-milestone/); [Bitcoinist](https://bitcoinist.com/hoskinson-cardano-path-quantum-resistance/amp)
- Aug 2026: **CIP-0197** (ZK-proof-based protection for ADA wallets without address migration, an intermediate defence) and CPS-0034 entered formal community review. A separate proposal would add PQ signature verification to **Plutus** (hard fork; doesn't change wallet signatures). — [CoinGape](https://coingape.com/cardano-opens-review-on-quantum-proof-wallet-cip-as-upgrade-2026-gains-momentum/); [Yellow](https://yellow.com/news/cardano-ada-wallet-quantum-risk-cip-0197); [Bitcoinist](https://bitcoinist.com/cardano-cip-0197-targets-quantum-proof-wallet-protection/)
- The IOG "Cardano Vision 2026" research program includes quantum-secure replacements for core primitives. — [IOG](https://www.iog.io/news/cardano-vision-2026-the-research-program-securing-cardano)
- Status: **research-only** (CIPs in review, not merged/activated). known_pq.json had no sources for this coin; the URLs above can be added.

**TRX (TRON)**
- Committee approved **Proposal No. 20628** on 2 Jul 2026, activating PQ signatures on the **Nile testnet**; Justin Sun announced on 3 Jul 2026. Build: GreatVoyage-v4.8.2-PQ1-build1; by Oct 2026 the Nile release page listed GreatVoyage-Nile-v4.8.2.3-PQ1-build1 ("Anaxagoras"). — [CryptoBriefing](https://cryptobriefing.com/tron-post-quantum-signatures-testnet/); [Crypto Times](https://www.cryptotimes.io/2026/07/03/justin-suns-tron-activates-quantum-resistant-signatures-on-nile-testnet/); [Cointelegraph](https://cointelegraph.com/news/justin-sun-says-trons-post-quantum-cryptography-has-gone-live-on-testnet)
- Algorithm reports **conflict**: some say initial support is **FN-DSA-512** (Falcon) only; others say Falcon-512 + **ML-DSA-44**. — [KuCoin flash](https://www.kucoin.com/news/flash/tron-launches-quantum-resistant-signatures-on-testnet); [CoinEdition](https://coinedition.com/tron-pioneers-post-quantum-security-with-new-nile-testnet-upgrade/)
- Mainnet needs further testing + governance approval; **no mainnet date**. Sun earlier promised a Q3 2026 mainnet rollout, and that has not happened. — [CryptoBriefing](https://cryptobriefing.com/tron-post-quantum-cryptography-mainnet-ready/); [The Block](https://www.theblock.co/post/397572/justin-sun-says-tron-launching-post-quantum-upgrade-plan)
- Correction to known_pq.json: it says "testnet Nile (10/2026)". The first activation was **July 2026**; October is the later 4.8.2.3 build.

**TON (Toncoin)**
- No TON Foundation PQ assessment, roadmap or prototype found. A third-party tracker (draft, medium confidence, as of 2026-06-01) says TON uses Ed25519 for wallets, validators and P2P with no PQ/hybrid path. — [qrindex (third-party)](https://qrindex.pages.dev/projects/toncoin/)
- Status: **none found**.

**AVAX (Avalanche)**
- Community ACP idea "AIP-QR-001: Staged Transition to Quantum-Resistant Cryptography" (open PR #278 on the ACPs repo), still under review, **not accepted**. — [Avalanche forum](https://forum.avax.network/t/acp-idea-staged-transition-to-quantum-resistant-cryptography-aip-qr-001/7055)
- Oct 2026: Ava Labs CEO Emin Gün Sirer said AI exploiting buggy software is the nearer risk than quantum breaking ECDSA, that **no immediate protocol changes** are coming, and gave no timeline. Ava Labs is "exploring backup cryptography". — [CryptoBriefing](https://cryptobriefing.com/ava-labs-backup-cryptography-ai-security/)
- Status: **research-only**.

**DOT (Polkadot)**
- A Web3 Foundation PQ roadmap on the Polkadot forum says hashes are already PQ-secure. Signatures and VRFs need replacing or supplementing (Falcon, Dilithium/ML-DSA); VRF is to be replaced by a PQ randomness beacon. — [Polkadot forum](https://forum.polkadot.network/t/post-quantum-cryptography-roadmap-for-polkadot-and-jam/13232)
- A draft Fellowship RFC (Jeff Burdges) proposes host calls for PQ signatures and **hybrid PQ+EC accounts**. — [Polkadot Fellows RFC draft](https://polkadot-fellows.github.io/RFCs/new/0000-pq_accounts.html)
- Status: **research-only** (draft RFC, no accepted timeline). No live rollout found.

**LTC (Litecoin)**
- The official Litecoin account claimed (Nov 2025) that MWEB addresses are quantum resistant. MWEB lead dev David Burkett said at the Jun 2026 Litecoin Summit that "no cryptocurrency on earth is quantum safe", so the claim should be treated as marketing. No funded migration exists. — [Quantum Zeitgeist](https://quantumzeitgeist.com/quantum-resistant-cryptocurrency/); [Cointelegraph feature](https://cointelegraph.com/features/blockchains-prepare-quantum-threat-bitcoin-debate-timeline) (these were surfaced by search; I did not fetch the full articles to pin which outlet carries the Burkett quote)
- Status: **none found** (no official plan).

**BCH (Bitcoin Cash)**
- **Quantumroot** vaults (script-level, opt-in PQ spending using BCH's VM) are reported live on mainnet after the May 2026 upgrade. — [The Quantum Insider](https://thequantuminsider.com/2026/11/05/bitcoin-cash-proposal-seeks-path-to-quantum-resistant-transactions/); [Blockmedia (KR)](https://www.blockmedia.co.kr/archives/1009381)
- **CHIP-2026-06** (published 10 Jun 2026 by "mainnet_pat") adds PQ and hybrid signature options. A PQ verifier went live on BCH **chipnet** on 14 Aug 2026; a BCHN merge request exists. It was up for **lock-in on 15 Nov 2026**, with mainnet activation targeted for **15 May 2027**. — [The Quantum Insider](https://thequantuminsider.com/2026/11/05/bitcoin-cash-proposal-seeks-path-to-quantum-resistant-transactions/); [CryptoTicker](https://cryptoticker.io/en/bitcoin-cash-quantum-signatures-lock-in/); [TradingView/CoinMarketCal](https://www.tradingview.com/news/coinmarketcal:e48784afa094b:0-bitcoin-cash-post-quantum-verifier-goes-live-on-bch-chipnet-14-aug-2026/)
- Status: **live (opt-in script-level)**; native PQ sigs = testnet (chipnet), lock-in outcome unverified.

**DOGE (Dogecoin)**
- No Dogecoin PQ proposal found in 2025–2026 searches. Status: **none found**.

### Inferences
- Ranked on PQ readiness: BCH ≈ TRX > SOL (opt-in only, with a bug history) > ETH ≈ XRP (credible dated official roadmaps; ETH has the strongest crypto-agility design via AA) > BNB (tested PoC) > ADA ≈ DOT ≈ BTC ≈ AVAX (research/draft) > TON ≈ LTC ≈ DOGE (nothing).
- Opt-in vaults (SOL Winternitz, BCH Quantumroot) protect only users who move funds into them. Validators and consensus stay on ECC/Ed25519, so the "live" label overstates network-level readiness.
- TRON's testnet is real (governance proposal + builds), but its algorithm details conflict across reports. Its earlier Q3-2026 mainnet promise slipped, so treat Sun's timelines with caution.
- For the report: known_pq.json should be updated for bitcoin (→ research-only), solana (note: app-level only + bug), tron (date July 2026), cardano/ripple (add sources), and gain new entries for binancecoin, the-open-network, avalanche-2, polkadot, litecoin, bitcoin-cash, dogecoin.

### Gaps
- BCH CHIP-2026-06 lock-in result (15 Nov 2026): no post-deadline coverage found.
- Whether Ethereum's Hegotá included EIP-8141, and its mainnet date.
- Which algorithm XRPL chose; whether the H2-2026 devnet launched.
- TRON's exact algorithm set (FN-DSA-512 only vs + ML-DSA-44): reports conflict, and the TRON GitHub release notes were not checked.
- Some trackers reportedly list Toncoin as "Gram (prev. Toncoin)" (possible rebrand). Unverified.
- No official BTC developments on BIP-360/361 after Apr 2026 surfaced.

## 2. Supply cap: max supply, circulating % of max, mechanics, recent policy changes

### Takeaway
Hard caps: BTC (21M, ~95.8% mined), LTC (84M, ~92.6%), BCH (21M, ~95.6%), AVAX (720M, ~62%), ADA (45B, ~80.5% circulating), XRP (100B fixed pre-mined, ~65–66.5% circulating, rest in escrow), BNB (no new issuance, burning toward 100M). DOT moved from uncapped to a **2.1B governance hard cap** (issuance cut 14 Mar 2026). No cap: ETH (slightly inflationary in 2026), SOL (~3.5–4% inflation; faster disinflation voted Aug 2026), TRX (near-flat net issuance), TON, DOGE (fixed 5.256B/yr).

| Coin | Max supply | Circulating / max (date) | Mechanics / recent change |
|---|---|---|---|
| BTC | 21,000,000 | ~20.11M ≈ 95.8% (14 Nov 2026) | Halvings; last coin ~2140; 2.8–3.8M est. lost |
| ETH | none | n/a | Net inflation ~0.64% YTD to 9 Oct 2026 (burn offset only ~2% of issuance) |
| BNB | no fixed max; target 100M via burns | total ≈131.51M after 37th burn (19 Oct 2026) | Quarterly Auto-Burn (1.646M BNB) + BEP-95 gas burn |
| SOL | none | n/a (total ~600M+) | Inflation ~3.5–4%; disinflation 15%→30%/yr passed Aug 2026 (activation unconfirmed); terminal 1.5% |
| XRP | 100B (all pre-mined) | ~65–66.5B ≈ 65–66.5% (2026 snapshots) | 1B/month escrow unlock, 60–80% re-locked; small fee burn |
| ADA | 45B | 36.24B ≈ 80.5% (epoch 636, Jun 2026) | Reserves drawn down each epoch for rewards (~14% left in Apr 2026) |
| TRX | none | total ≈94.9B (Jul 2026) | Mint vs fee-burn near balance (+0.075% over 90d to 14 Jun 2026) |
| TON | none | ~5.15B total (Mar 2026) | Validator emission minus fee burn |
| AVAX | 720M hard cap | ~431.8–446.7M ≈ 60–62% (late Nov 2026) | Fees burned (~0.2M/qtr) < staking mint (~2.9M/qtr) |
| DOT | 2.1B (governance cap, Ref. 1710) | not obtained | Issuance cut 120M→55M/yr on 14 Mar 2026; −13.14% of remaining every 2 yrs |
| LTC | 84M | ~77.76M ≈ 92.6% (27 Oct 2026) | Halvings; ~1.7%/yr |
| BCH | 21M | ~20.08M ≈ 95.6% (2 Sep 2026) | Halvings; ~0.82%/yr |
| DOGE | none | ~156.1–156.5B (Sep–late 2026) | Fixed 10,000 DOGE/block ≈ 5.256B/yr (~3.2–3.4%) |

### Cited Findings
- **BTC**: mined supply passed 20M on 9 Mar 2026 (>95.2% of cap). — [The Block](https://www.theblock.co/post/392660/bitcoin-mined-supply-hits-20-million-btc). ~20.11M (95.77%) as of 14 Nov 2026; 2.8–3.8M BTC est. lost. — [CoinStats](https://coinstats.app/news/3bbc0cb44ddc926b0ef593d10b088fbd577300bf73b1832b10799e64706540aa_How-many-bitcoin-are-there-2011-million-with-around-29-million-lost/)
- **ETH**: through 9 Oct 2026, ~796,623 ETH issued vs ~16,525 burned, so supply is ~0.64% higher (burn offset ~2.07% of issuance). — [CryptoSlate](https://cryptoslate.com/eth-fee-burns-cover-just-2-of-new-coins-printed-in-2026/). The "Tapered Issuance Burn" proposal (0.5% inflation at 20% staked, 0% at 50%) is not adopted as far as found. — [KuCoin flash](https://www.kucoin.com/news/flash/ethereum-proposes-tapered-issuance-burn-to-curb-staking-inflation); [The Block](https://theblock.co/post/410643)
- **BNB**: 37th quarterly Auto-Burn completed 19 Oct 2026, burning 1,646,196.44 BNB (~$1.197B). Remaining total supply is 131,512,085 BNB; the target is 100M. Burn size depends on BNB price and block count, and the formula was adjusted after the Lorentz/Maxwell faster-block upgrades. — [Blockonomi](https://blockonomi.com/bnb-chain-completes-37th-bnb-burn-removing-1-65m-bnb-from-supply/); [CryptoSlate](https://cryptoslate.com/bnb-chain-burns-1-2b-in-october-tokens-leaving-real-supply-impact-hidden/)
- **SOL**: no max supply; schedule is 8% start, −15%/yr, terminal 1.5%. — [Solana docs](https://solana.com/docs/economics/inflation/terminology). The 2026 rate is estimated at ~3.5–4% (sources vary). — [DEV analysis Jun 2026](https://dev.to/mrnasdog/sol-inflation-analysis-june-2026-staking-issuance-disinflating-each-year-2ogc). First binding on-chain governance vote (SGP-0002, tracking SIMD-0411/SIMD-0550) passed ~28 Aug 2026 with 67.0% (176.29M vs 66.19M SOL), doubling disinflation 15%→30%/yr with the 1.5% terminal unchanged. — [Decrypt](https://decrypt.co/376825/solana-sol-disinflation-vote-passes). Conflicting: one report says SGP-0002/0003 failed on 27 Aug. — [KuCoin flash](https://www.kucoin.com/news/flash/solana-s-double-disinflation-proposals-fail-to-secure-approval-in-on-chain-vote). CryptoSlate says it is not yet live and needs SIMD-0550 implementation and activation. — [CryptoSlate](https://cryptoslate.com/?p=558802)
- **XRP**: 100B fixed max. Up to 1B XRP is released from escrow monthly, with 60–80% typically re-locked (net ~200–300M/month). Circulating ~65B–66.5B, escrow ~32.6–33.3B (sources differ). — [CryptoSlate](https://cryptoslate.com/the-real-drivers-of-xrp-supply-a-guide-to-understand-ripples-monthly-releases-and-what-matters/); [crypto.news](https://crypto.news/how-ripples-xrp-escrow-works-monthly-unlock-explained/); [DEXTools](https://www.dextools.io/tutorials/how-many-xrp-are-there-total-supply-and-escrow-mechanism)
- **ADA**: 45B max. Circulation 36,235,172,255 ADA (80.52%) at epoch 636 (began 8 Jun 2026); reserves 6.42B (14.27%) at epoch 626; treasury ~1.62B. — [cardano.org supply](https://cardano.org/insights/supply/?epoch=636); [cardano.org epoch 626](https://cardano.org/insights/supply/)
- **TRX**: no cap. Over 90 days to 14 Jun 2026, ~351.9M TRX minted vs ~280.8M burned (net ≈ +0.075%). Total ≈ 94.9B in late Jul 2026 (chart hard to read). — [DEV analysis](https://dev.to/mrnasdog/trx-inflation-analysis-june-2026-rewards-minted-fees-burned-near-balance-3ho2); [Tronscan chart](https://tronscan.org/data/charts/trx/generated-burned)
- **TON**: no hard cap; ~5.15B supply (Mar 2026); net inflation = validator emission − fee burn. — [MEXC tokenomics](https://www.mexc.com/price/TON/tokenomics); [DEXTools guide](https://www.dextools.io/tutorials/ton-tokenomics-toncoin-supply-distribution-inflation-guide-2026); [ton.app](https://ton.app/journal/guide/toncoin-tokenomics-inflation-burning-and-the-ecosystem-economy)
- **AVAX**: 720M hard cap; all fees burned. — [Avalanche support FAQ](https://support.avax.network/en/articles/6912428-tokenomics-faq); [avax.network](https://www.avax.network/about/tokens). Burn ~0.2M/qtr vs staking mint ~2.9M/qtr (Jul 2026). — [DEV analysis](https://dev.to/mrnasdog/avax-inflation-analysis-july-2026-the-staking-mint-now-outruns-a-shrunken-fee-burn-3b60). Circulating 431.77M–446.74M (late Nov 2026). Next unlock 24 Jan 2027: 1.67M AVAX. — [MEXC](https://www.mexc.com/price/AVAX/tokenomics); [DefiLlama](https://defillama.com/unlocks/avalanche). Foundation outlined a tokenomics framework at Summit 2026 (not read in detail). — [CryptoBriefing](https://cryptobriefing.com/avalanche-avax-tokenomics-summit-2026/)
- **DOT**: Referendum 1710 passed (81%) and set a **2.1B cap**. Issuance cut from 120M to 55M DOT/yr on 14 Mar 2026 (runtime changes from 12 Mar), then reduced by 13.14% of remaining unminted supply every 2 years. Cap approached ~2160. — [Polkadot forum](https://forum.polkadot.network/t/changes-on-polkadot-in-march-2026/17101); [Parity blog](https://parity.io/blog/refining-polkadots-economic-architecture-issuance-DOT-DAP-and-network-adjustments); [Cointelegraph](https://cointelegraph.com/news/polkadot-dao-approves-2-1b-hard-cap-dot-supply). Note: the cap is set by governance, so it is less immutable than BTC's consensus-rule cap.
- **LTC**: 84M cap; ~77.76M (27 Oct 2026), ~1.7%/yr. — [CoinLaw](https://coinlaw.io/litecoin-statistics/); [Phemex](https://phemex.com/academy/litecoin-vs-bitcoin-cash-cap-comparison)
- **BCH**: 21M cap; ~20.08M (2 Sep 2026), ~0.82%/yr. — [Phemex](https://phemex.com/academy/litecoin-vs-bitcoin-cash-cap-comparison)
- **DOGE**: no max; 10,000 DOGE/block since block 600,000 ≈ 5.256B/yr; ~156.08B (Sep 2026, CoinGecko figure cited) to ~156.46B; inflation ~3.2–3.4%. A Jan-2025 community idea to cut to 1,000/block is discussion only. — [KuCoin blog](https://www.kucoin.com/blog/in-how-many-dogecoins-are-there-in-2026-a-deep-dive-into-doge-supply); [Analytics Insight](https://www.analyticsinsight.net/dogecoin/how-many-dogecoins-exist-in-2026-full-supply-explained); [DEV analysis](https://dev.to/mrnasdog/doge-inflation-analysis-june-2026-a-fixed-mint-with-nothing-to-burn-it-back-10j2)

### Inferences
- "Bitcoin-like" scarcity (fixed cap set by consensus rule, issuance mostly done): BTC, BCH, LTC best. Then ADA (fixed 45B, ~80% out) and AVAX (720M cap, ~62% out, but issuance currently outpaces burns). XRP is capped and fully pre-mined, but escrow releases add supply monthly.
- DOT now qualifies as "capped", but via governance (Ref. 1710), not via an immutable rule.
- BNB has no new issuance and shrinking total supply, but the 100M target is a policy, not a protocol constant.
- ETH, SOL, TRX, TON and DOGE fail a strict "max supply" test.

### Gaps
- Live CoinGecko/CMC figures could not be retrieved (api.coingecko.com and coinmarketcap.com are blocked in this session). Numbers are dated snapshots from secondary trackers.
- DOT circulating/total supply as of Dec 2026, and confirmation that the 14 Mar 2026 issuance cut executed on-chain.
- SOL: whether the 30% disinflation (SIMD-0550) activated, and on which epoch.
- ETH and SOL exact total supply Dec 2026.
- BNB circulating vs total distinction (reports give total only).

## 3. Activity: latest commits on main repo (90-day window = after ~2026-09-06)

### Takeaway
All 13 pass the 90-day activity test. Every main repo has commits in Nov–Dec 2026. The least recent are Litecoin (13 Nov 2026, low cadence) and TON (23 Nov 2026).

### Cited Findings
| Coin | Repo (branch) | Latest commit observed | Top commit |
|---|---|---|---|
| BTC | bitcoin/bitcoin (master) | 2026-12-04 | Merge #36832 "test: speed up wallet unit test" — [GitHub](https://github.com/bitcoin/bitcoin/commits/master) |
| ETH | ethereum/go-ethereum (master) | 2026-12-05 | "beacon/light: verify sync committee signatures under the signature slot fork (#36288)" — [GitHub](https://github.com/ethereum/go-ethereum/commits/master) |
| BNB | bnb-chain/bsc (master) | 2026-12-03 | "core/txpool/blobpool: emit tx events after unlocking (#3915)" — [GitHub](https://github.com/bnb-chain/bsc/commits/master) |
| SOL | anza-xyz/agave (master) | 2026-12-03 | dependabot bump pretty-hex (#17236) — [GitHub](https://github.com/anza-xyz/agave/commits/master) |
| XRP | XRPLF/rippled (develop) | 2026-12-05 | "refactor: Remove redundant BatchSigner checks from Batch preflight (#8743)" — [GitHub](https://github.com/XRPLF/rippled/commits/develop) |
| ADA | IntersectMBO/cardano-node (master) | 2026-12-04 | Merge PR #6787 — [GitHub](https://github.com/IntersectMBO/cardano-node/commits/master) |
| TRX | tronprotocol/java-tron (develop) | 2026-12-01 | "chore(branch): merge master into develop (#7134)" — [GitHub](https://github.com/tronprotocol/java-tron/commits/develop) |
| TON | ton-blockchain/ton (master) | 2026-11-23 | Merge PR #2640 from testnet — [GitHub](https://github.com/ton-blockchain/ton/commits/master) |
| AVAX | ava-labs/avalanchego (master) | 2026-12-02 | "Skip flaky TestClientCancelWebsocket (#6475)" — [GitHub](https://github.com/ava-labs/avalanchego/commits/master) |
| DOT | paritytech/polkadot-sdk (master) | 2026-12-04 | "Fix XCM refund formula… (#14097)" — [GitHub](https://github.com/paritytech/polkadot-sdk/commits/master) |
| LTC | litecoin-project/litecoin (master) | 2026-11-13 (previous: 2026-09-09 "v0.21.5.8") | Merge PR #1117 — [GitHub](https://github.com/litecoin-project/litecoin/commits/master) |
| BCH | bitcoin-cash-node (GitLab, master) | 2026-12-02 | Merge branch 'fix_psbt_segv' — [GitLab](https://gitlab.com/bitcoin-cash-node/bitcoin-cash-node/-/commits/master) |
| DOGE | dogecoin/dogecoin (master) | 2026-11-30 | Merge PR #4097 / #4102 / #4101 — [GitHub](https://github.com/dogecoin/dogecoin/commits/master) |

### Inferences
- Activity is not a differentiator in this group. If ranking needs nuance, Litecoin's main repo shows a low cadence (only a few commits between Sep and Nov 2026), unlike the daily merges at BTC, ETH, XRP and DOT.
- Pipeline note: GitHub search API limits apply to `s4`. GitHub web commit pages were fetchable through WebFetch here, but raw curl to github.com was refused by the session proxy (403 "GitHub access to this repository is not enabled").

### Gaps
- Only one repo per coin was checked (e.g. not Firedancer, Lighthouse/Prysm, ton-blockchain monorepos besides `ton`).
- Commit dates come from WebFetch summaries of the commit pages. I did not verify timezone-level precision.

## 4. Binance spot listing status

### Takeaway
I found no delisting or Monitoring-Tag notice for any of the 13 coins. The 20 Nov 2026 Monitoring-Tag update added BANK, INIT, MITO, ONE, THE and ZIL, none from this group. Binance's own spot market page was not checked directly.

### Cited Findings
- 20 Nov 2026 Monitoring Tag additions: Lorenzo (BANK), Initia (INIT), Mitosis (MITO), Harmony (ONE), THENA (THE), Zilliqa (ZIL). The Seed Tag was removed from MORPHO and HYPE. The tag is not itself a delisting. — [Blockchain Reporter](https://blockchainreporter.net/binance-monitoring-tag-six-tokens/); [Coinfomania](https://coinfomania.com/binance-updates-monitoring-tags-adding-bank-and-others-today/)
- BNB Chain's own quarterly burns are executed by the BNB Foundation (BNB remains Binance's native token). — [Blockonomi](https://blockonomi.com/bnb-chain-completes-37th-bnb-burn-removing-1-65m-bnb-from-supply/)

### Inferences
- All 13 are very likely still spot-traded on Binance; delisting any top-cap L1 would be major news and none surfaced.

### Gaps
- No direct check of binance.com/en/markets or Binance's announcement list (not attempted; the CoinGecko/CMC hosts were blocked and Binance pages are JS-rendered). The pipeline's `s1` step should confirm from the exchangeInfo endpoint.
- TON's possible rename to "Gram" (seen on some trackers) could affect the Binance symbol mapping. Unverified.

## 5. Notable risks

### Takeaway
The biggest PQ-related risks: Bitcoin's governance fight over freezing vulnerable coins (BIP-361), real bugs in early PQ libraries (Solana's solana-winternitz v0.1.x missing checksum), large throughput costs of PQ signatures (BNB measured −40% TPS), and marketing claims ahead of substance (Litecoin MWEB, Justin Sun's slipped mainnet timeline).

### Cited Findings
- BTC: BIP-361 would freeze coins left in quantum-vulnerable outputs ~5 years after activation; critics call it confiscation. The migration is expected to take years. — [Cointelegraph](https://cointelegraph.com/news/bitcoin-devs-and-researchers-propose-freezing-quantum-vulnerable-coins-bip-361); [CoinDesk](https://www.coindesk.com/tech/2026/04/15/bitcoin-developers-are-trying-to-build-quantum-defenses-your-coins-could-pay-the-price)
- SOL: solana-winternitz 0.1.x had no checksum (signature malleable to another message). Replacements are unaudited, and the old versions are still downloadable. — [Solana Compass](https://solanacompass.com/news/winternitz-shield-solana-foundation-researcher-releases-tool-for-the-missing-checksum-in-solana-winternitz-v01)
- BNB: ML-DSA-44 signatures are 37x larger (65→2,420 B), and native-transfer TPS fell ~40% in the test. — [BNB Chain blog](https://www.bnbchain.org/en/blog/bsc-post-quantum-cryptography-migration-report)
- ETH: PQ signatures are much larger and raise fee/throughput concerns; the timeline (~2029) is a target, not a commitment. — [CryptoSlate](https://cryptoslate.com/ethereums-massive-fee-shock-new-post-quantum-signatures-are-40x-larger-threatening-to-crush-network-throughput-and-user-costs/); [ethereum.org](https://ethereum.org/roadmap/future-proofing/)
- ADA: Hoskinson says premature PQ could slow the chain ~10x. — [CryptoSlate](https://cryptoslate.com/cardano-founder-outlines-post-quantum-security-strategy-amid-microsoft-chip-milestone/)
- TRX: mainnet PQ promised for Q3 2026 has not shipped; algorithm reporting is inconsistent. — [The Block](https://www.theblock.co/post/397572/justin-sun-says-tron-launching-post-quantum-upgrade-plan); [CryptoBriefing](https://cryptobriefing.com/tron-post-quantum-cryptography-mainnet-ready/)
- XRP roadmap was triggered by Google Quantum AI research estimating ~500k physical qubits could break ECC. — [CryptoSlate](https://cryptoslate.com/ripple-sets-2028-deadline-to-harden-xrpl-after-googles-quantum-research-sharpens-attack-risk/)
- SOL supply-policy contention: the disinflation vote passed by ~0.33 pp, reportedly after Kraken switched its vote at the last minute. — [CryptoBriefing](https://cryptobriefing.com/helius-labs-solana-disinflation-proposal/); [Decrypt](https://decrypt.co/376825/solana-sol-disinflation-vote-passes)
- AVAX: the CEO publicly deprioritises quantum ("AI more likely to exploit buggy software"). — [CryptoBriefing](https://cryptobriefing.com/ava-labs-backup-cryptography-ai-security/)

### Inferences
- For a "quantum-ready + scarce + active" screen, no coin in this group scores well on all three. Candidates with partial fits:
  - **BCH**: hard cap 21M, opt-in PQ vault live, native PQ CHIP pending, active.
  - **BTC**: best scarcity, but PQ is only at draft-BIP stage and the governance fight is contentious.
  - **XRP**: capped, official 2028 PQ roadmap, but escrow releases add supply.
  - **ADA / AVAX**: capped, but PQ is research-only.
  - **ETH**: strongest PQ/agility roadmap, but uncapped.
  - **TRX**: furthest along on PQ (testnet), but uncapped.

### Gaps
- No audit reports found for any of these chains' PQ implementations (TRON Nile PQ build, BCH Quantumroot, Falcon in Agave/Firedancer).
- No information found on Dogecoin or TON governance positions regarding quantum risk.
