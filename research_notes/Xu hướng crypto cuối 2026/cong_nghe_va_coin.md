# Xu hướng công nghệ blockchain 2026 (ngoài chống lượng tử) và vị trí của các coin đã chọn (tính đến 2026-12-05)

**Phương pháp và giới hạn (đọc trước):** 30 lượt WebSearch. WebFetch không dùng được: các host `a16zcrypto.com`, `theblock.co`, `en.cryptonomist.ch`, `forklog.com` không phân giải được trong phiên này (cần cho phép trong cài đặt mạng của phiên nếu muốn mở trực tiếp). Vì vậy **mọi con số dưới đây lấy từ đoạn trích kết quả tìm kiếm**, chưa mở tài liệu gốc để đối chiếu. Nhiều nguồn là tin tổng hợp (KuCoin flash, MEXC, Binance Square, blog nhà cung cấp) và được ghi chú "(nguồn thứ cấp)". Khi số liệu mâu thuẫn, ghi cả hai. "Đã chạy/đã áp dụng" được tách khỏi "mới công bố/kế hoạch". Không có lời khuyên đầu tư.

Ghi chú bối cảnh: a16z **không** thấy phát hành "State of Crypto 2026"; bản mới nhất tìm được là State of Crypto 2025 (10/2025). Electric Capital có vẻ đã dừng báo cáo developer thường niên (bản cuối 2024, chuyển sang "Open Dev Data").

---

## Câu hỏi 1: Ngành đang đi theo những hướng công nghệ chính nào trong 2026?

### Takeaway
Năm 2026 không có "chuỗi mới thắng tất cả"; trọng tâm dịch sang hạ tầng thanh toán stablecoin (chuỗi chuyên stablecoin, RWA), quyền riêng tư (privacy), intents/chain abstraction, thanh toán cho AI agent (x402), và ZK đi vào lõi Ethereum. Ngược lại, restaking và mô hình "DA module riêng" (Celestia) suy yếu rõ.

### Cited Findings

**Bức tranh tổng (a16z và các nguồn định hướng)**
- a16z "Big Ideas 2026" nêu stablecoin, token hóa (tokenization) và privacy là chủ đề chính của 2026 — [Yahoo Finance](https://finance.yahoo.com/news/vc-firm-a16z-flags-stablecoins-102355858.html)
- a16z (Ali Yahya) cho rằng privacy là "con hào" (moat) cạnh tranh then chốt năm 2026: tài chính cần privacy trước khi lên chuỗi và gần như chưa blockchain nào có; một số ít chuỗi privacy có thể nắm phần lớn thị trường — [The Block 7/1/2026](https://www.theblock.co/news/business/2026-01-07-andreessen-horowitz-crypto-privacy-2026-384590); [a16z crypto: Privacy trends for 2026](https://www.a16zcrypto.com/posts/article/privacy-trends-moats-quantum-data-testing)
- a16z (Scott Kominers) đề xuất "Know Your Agent" (KYA): AI agent cần chứng chỉ ký mật mã liên kết với chủ sở hữu, giới hạn và trách nhiệm pháp lý để giao dịch — [a16z Big Ideas 2026 part 3](https://a16z.com/newsletter/big-ideas-2026-part-3/); [a16z crypto: AI in 2026](https://www.a16zcrypto.com/posts/article/trends-ai-agents-automation-crypto)
- a16z nói "phần tiếp theo của crypto vượt ra ngoài việc tạo blockchain mới" — [The Block 9/1/2026](https://www.theblock.co/news/business/2026-01-09-crypto-future-beyond-blockchains-a16z-384892)
- State of Crypto 2025 (10/2025): các blockchain xử lý >3.400 TPS; ETP crypto nắm ~175 tỷ USD (+~169% so với năm trước) — [Decrypt](https://decrypt.co/345470/crypto-finally-growing-up-vc-giant-andreessen-horowitz)
- Số commit hằng tuần của dev crypto giảm khoảng 75% kể từ đầu 2025 (số liệu Artemis, 3/2026; nguồn thứ cấp) — [BlockEden 17/3/2026](https://blockeden.xyz/es/blog/2026/03/17/crypto-developer-activity-drops-ai-reshapes-web3-productivity/); [CoinLaw](https://coinlaw.io/blockchain-developer-activity-statistics/)

**1. Chain abstraction / intents**
- NEAR Intents: người dùng nêu "ý định" (vd. đổi token A ở chuỗi X sang B ở chuỗi Y), solver thực thi. Hoạt động trên ~35 chuỗi (7/2026) — [Blockchain.news](https://blockchain.news/flashnews/near-intents-volume-tops-22-billion)
- Số liệu chi tiết ở Câu hỏi 2 và mục NEAR ở Câu hỏi 3.

**2. Account abstraction / smart wallet / passkey**
- EIP-7702 (đi kèm nâng cấp Pectra 5/2025) cho phép ví EOA thường ủy quyền cho mã hợp đồng; >11.000 lượt ủy quyền trong tuần đầu — [The Block 15/5/2025](https://www.theblock.co/news/ecosystems/2025-05-15-smart-wallet-adoption-surges-after-pectra-upgrade-354414)
- >30 triệu smart account (ERC-4337 + EIP-7702 cộng lại) trên Ethereum và rollup vào giữa 2026 (nguồn nhà cung cấp) — [Banxa](https://banxa.com/learn/security-and-self-custody/what-are-passkey-wallets)
- Dữ liệu Bundle Bear: >6,6 triệu ví có ủy quyền EIP-7702 đang hoạt động; 1,2 triệu tài khoản 7702 "không phải của hacker" giao dịch trong 12/2025 — [DEV Community / Etherspot](https://dev.to/etherspot/ethereum-in-2025-becomes-global-infrastructure-vitalik-on-decentralization-vs-ux-l2beat-on-3ko2)
- Rủi ro: một hướng dẫn (11/2026) trích nghiên cứu USENIX Security 2026 cho thấy tỷ lệ lớn các ủy quyền EIP-7702 đời đầu dẫn tới hợp đồng độc hại; tài khoản 7702 vẫn giữ khóa riêng EOA gốc, có thể vượt quy tắc bảo mật của smart account — [CoinPaprika](https://coinpaprika.com/cs/education/smart-accounts); [Alchemy](https://www.alchemy.com/blog/account-kit-now-supports-eip-7702)

**3. ZK đi vào chính thống (zkVM, real-time proving, L1 zkEVM)**
- Mục tiêu "real-time proving" của Ethereum Foundation (EF, 7/2025): chứng minh 99% block mainnet trong ≤10 giây, phần cứng ~100.000 USD, ≤10 kW — [EF blog 10/7/2025](https://blog.ethereum.org/2025/07/10/realtime-proving)
- EF (18/12/2025): real-time proving đã đạt — các zkVM tham gia chứng minh 99% block mainnet dưới 10 giây trên phần cứng mục tiêu; chuyển trọng tâm sang an ninh — [EF blog 18/12/2025](https://blog.ethereum.org/2025/12/18/zkevm-security-foundations)
- Mục tiêu an ninh: 100-bit provable security vào 5/2026, 128-bit vào 12/2026 — [CryptoSlate](https://cryptoslate.com/ethereum-foundation-refocuses-to-security-over-speed-sets-strict-128-bit-rule-for-2026/)
- Lộ trình L1-zkEVM 2026 của EF: tích hợp bằng chứng zkEVM vào giao thức lõi; ePBS (dự kiến trong hard fork "Glamsterdam") mở rộng cửa sổ chứng minh từ ~1–2 giây lên 6–9 giây — [Ethereum Magicians](https://ethereum-magicians.org/t/l1-zkevm-roadmap-2026-integrating-zkevm-proofs-into-ethereums-core-protocol/27595)
- Trạng thái: xác minh zkEVM ở L1 vẫn đang nghiên cứu, chưa tích hợp vào client sản xuất (trang có thể cũ hơn cập nhật 12/2025) — [ethereum.org](https://ethereum.org/roadmap/zkevm/)
- Lo ngại: chứng minh thời gian thực hiện cần cụm ~12 GPU, đặt ra rủi ro tập trung prover — [CryptoSlate](https://cryptoslate.com/ethereum-wants-home-validators-to-verify-proofs-but-a-12-gpu-reality-raises-a-new-threat/?rand=6792)

**4. Thực thi song song / hiệu năng cao (Monad, Firedancer, Sui/Aptos)**
- Monad (EVM song song) ra mainnet 24/11/2025, 50,6% tổng cung MON bị khóa lúc ra mắt — [The Block](https://www.theblock.co/post/380094/monad-mainnet-launches)
- Monad: TVL ~355–410 triệu USD, ~2,1 triệu giao dịch/ngày (3–5/2026); thông lượng thực tế ~2.000–3.000 TPS so với mục tiêu 10.000 TPS (nguồn thứ cấp, mâu thuẫn nhẹ) — [BlockEden 12/4/2026](https://blockeden.xyz/blog/2026/04/12/monad-mainnet-parallel-evm-tps-vs-distribution-thesis/); [Yellow Research](https://yellow.com/research/monad-vs-solana-layer-1-adoption)
- Firedancer (client validator Solana của Jump) chạy bản đầy đủ trên mainnet 12/2025 sau >100 ngày chạy thử trong sản xuất — [The Block 12/12/2025](https://www.theblock.co/post/382411/jump-cryptos-firedancer-hits-solana-mainnet)
- Tỷ trọng stake chạy Firedancer đầy đủ: mâu thuẫn — ~1% (lộ trình, mở rộng ở H2/2026) so với ~11–14% (giữa–cuối 2026) — [MadeOnSol](https://madeonsol.com/blog/solana-2026-roadmap-alpenglow-firedancer); [DEXTools 6/2026](https://www.dextools.io/news/solana-firedancer-alpenglow-ecosystem-momentum-june-2026)
- Alpenglow (đồng thuận mới của Solana, finality dưới 1 giây): thời điểm mainnet mâu thuẫn (Q3/2026, 10/2026, hoặc "chưa có ngày" theo tin 5/2026) — [DEXTools 5/2026](https://www.dextools.io/news/solana-alpenglow-firedancer-jito-tvl-recovery-may-2026-news); [CryptoBriefing](https://cryptobriefing.com/jump-firedancer-ends-frankendancer-support/)

**5. Modular vs monolithic**
- Theo L2BEAT (qua CoinPaprika): ngày 16/10/2026 Celestia dùng ~0,14% dung lượng; ngày 5/11/2026 blob của Ethereum chiếm 86,5% giá trị L2 được bảo đảm, Celestia + EigenDA + Avail cộng lại ~2%; Mantle chuyển từ EigenDA về blob Ethereum (1/2026) — [CoinPaprika](https://coinpaprika.com/education/modular-blockchains/)
- Celestia bật giao thức Fibre trên mainnet với bản v10 ngày 20/10/2026 — [CoinPaprika](https://coinpaprika.com/education/modular-blockchains/)
- Một bài khẳng định lớp DA chiếm 40% rollup mới Q1/2026; không có nguồn gốc, mang tính quảng bá — [BYDFi](https://www.bydfi.com/en/cointalk/modular-blockchain-trends-2026-data-availability-ethereum)

**6. Interoperability**
- Circle CCTP chạy trên Stellar, USDC gốc di chuyển giữa Stellar và >23 chuỗi không cần token bọc (nguồn thứ cấp) — [Cointelegraph](https://cointelegraph.com/news/stellar-tokenized-rwa-market-nears-4b-after-fourfold-2026-growth)
- NEAR Intents (35 chuỗi) đóng vai trò lớp interop dựa trên intent — [Blockchain.news](https://blockchain.news/flashnews/near-intents-volume-tops-22-billion)

**7. Privacy trên chuỗi hồi sinh**
- EF lập "Privacy Cluster" ngày 8/10/2025 với 47 nhà nghiên cứu/kỹ sư, do Igor Barinov điều phối — [EF blog](https://blog.ethereum.org/2025/10/08/privacy-commitment); [Decrypt](https://decrypt.co/343614)
- Kohaku: bộ SDK ví hướng privacy cho Ethereum, Vitalik demo tại Devcon 11/2025, đã có plugin cho Railgun và Privacy Pools — [The Block](https://www.theblock.co/post/379149/vitalik-buterin-unveils-kohaku-privacy-focused-framework-ethereum); [Cointelegraph](https://cointelegraph.com/news/ethereum-devs-unveil-kohaku-wallet-privacy-roadmap)
- Zcash: shielded supply 29,1% (4,94 triệu ZEC) cuối Q3/2026 — [Blockworks Q3/2026](https://blockworks.com/api/investor-report/zcash-token-holder-report-q3-2026/pdf)
- Mysten Labs (Sui) nhắm tới thanh toán riêng tư miễn phí — [The Block](https://www.theblock.co/post/400396/mysten-labs-abiodun-says-sui-processed-over-1-trillion-in-stablecoin-volume-since-august-as-it-eyes-free-private-payments)
- NEAR ra "Confidential Intents" ngày 25/2/2026 (swap/chuyển xuyên chuỗi trong môi trường riêng tư) — [KuCoin (nguồn thứ cấp)](https://www.kucoin.com/news/articles/enhancing-cross-chain-privacy-a-deep-dive-into-near-protocol-s-confidential-intents)

**8. Thanh toán cho AI agent (x402, ví agent)**
- x402 (giao thức của Coinbase dùng mã HTTP 402 để agent trả tiền theo lượt gọi): 196 triệu giao dịch trên 12 chuỗi, tổng giá trị >42 triệu USD tính đến 1/11/2026 — [Fireblocks](https://www.fireblocks.com/blog/agent-economy-numbers-x402-data)
- Visa/Artemis (7/2026): ~15 triệu USD khối lượng điều chỉnh qua 109,6 triệu giao dịch kể từ 5/2025 — [KuCoin blog (nguồn thứ cấp)](https://www.kucoin.com/blog/en-visa-accelerates-ai-agent-payments-x402-protocol-hits-15m-on-chain-volume)
- Xem Câu hỏi 2 về chất lượng số liệu.

**9. Chuỗi chuyên stablecoin ("stablechain")**
- Tempo (Stripe + Paradigm) mainnet 3/2026, phí trả bằng stablecoin, không có token biến động riêng; Arc (Circle) mainnet 16/9/2026 với nhóm validator gồm BlackRock, DTCC, Mastercard, Visa, Circle; Plasma (gắn Tether) "Mainnet Beta" 25/9/2025; Stable (gắn Bitfinex) mainnet 8/12/2025 — [Chainstack](https://chainstack.com/stablecoin-l1-comparison/)
- Arc lên sàn/được hỗ trợ bởi KuCoin, Binance, Kraken khi ra mắt — [HackerNoon](https://hackernoon.com/circles-arc-goes-live-with-kucoin-binance-and-kraken-as-stablecoin-rails-go-mainstream)

**10. Khả năng lập trình trên Bitcoin**
- OP_CAT (BIP-347): đặc tả "Complete" nhưng chưa có tham số kích hoạt soft fork trên mainnet — [BIP-347 GitHub](https://github.com/bitcoin/bips/blob/master/bip-0347.mediawiki); [Spark glossary](https://www.spark.money/glossary/op-cat)
- Bài 4/2026: OP_CTV (không phải OP_CAT) là đề xuất covenant lần đầu có tham số kích hoạt cụ thể; Citrea (ZK-rollup Bitcoin) ra mainnet 27/1/2026 với cầu BitVM2 "Clementine" (không cần soft fork) — [BlockEden 21/4/2026](https://blockeden.xyz/blog/2026/04/21/bitcoin-covenant-renaissance-op-ctv-lnhance-cat-bitvm2/)
- Bitcoin Cash: nâng cấp "Layla" kích hoạt 15/5/2026, thêm vòng lặp có giới hạn (OP_BEGIN/OP_UNTIL), hàm (OP_DEFINE/OP_INVOKE), toán tử bitwise và Pay-to-Script vào CashVM — [BCHN upgrade spec](https://upgradespecs.bitcoincashnode.org/2026-05-15-upgrade/); [Bitcoin.com News](https://news.bitcoin.com/bitcoin-com-supports-the-may-2026-bitcoin-cash-upgrade)

**11. Restaking / shared security**
- Restaking suy giảm mạnh: EigenLayer (đổi thương hiệu EigenCloud) TVL ước ~4,7–6,7 tỷ USD trong 2026 so với đỉnh >15–22 tỷ; toàn ngành từ ~31 tỷ (8/2025) xuống ~11 tỷ (nguồn thứ cấp, số liệu mâu thuẫn) — [KuCoin flash](https://www.kucoin.com/news/flash/kraken-redeems-107m-eth-from-eigencloud-as-restaking-tvl-drops-64); [DefiLlama Pro 6/2026](https://defillama.com/pro/eigenlayer-is-dead-long-live-eigencloud-lv92v1)
- Slashing EigenLayer lên mainnet 17/4/2025; doanh thu giao thức giảm 73% so với cùng kỳ ở Q1/2026 — [Spark Research](https://www.spark.money/research/ethereum-restaking-eigenlayer-risks)
- Vụ khai thác Kelp DAO (4/2026) được cho là rút ~280–293 triệu USD rsETH (nguồn chất lượng thấp, chưa xác minh) — [KuCoin Square](https://kucoin.com/square/post/content_6a509a6328ee51000797f834)

### Inferences
- Hai chủ đề được cả VC lẫn dữ liệu ủng hộ là stablecoin/RWA và privacy. AI-agent payments được nói nhiều nhưng tiền thật còn rất nhỏ.
- Ethereum đang "hút" lại các xu hướng (ZK ở L1, privacy qua Kohaku, AA qua 7702, blob DA), làm thu hẹp không gian cho các lớp module riêng như Celestia.
- Restaking là xu hướng 2024 đã thoái trào trong 2026; không nên coi là "xu hướng mạnh".

### Gaps
- Không mở được bài gốc a16z Big Ideas 2026 và không có báo cáo Electric Capital 2026, nên thiếu số liệu developer theo hệ sinh thái cho 2026.
- Ngày kích hoạt Glamsterdam/ePBS trên mainnet chưa xác nhận được.
- Ngày Alpenglow lên mainnet Solana và tỷ trọng stake Firedancer hiện tại mâu thuẫn, chưa có nguồn chính thức.
- Vụ Binance hot wallet bị xâm phạm qua ủy quyền EIP-7702 (29/10/2026) chỉ xuất hiện trong một nguồn (CoinPaprika), chưa kiểm chứng.

---

## Câu hỏi 2: Xu hướng nào có số liệu áp dụng thật trong 2026, xu hướng nào còn sớm?

### Takeaway
Có tiền thật và đã chạy: stablecoin/RWA (Stellar ~4 tỷ USD RWA; Sui hàng nghìn tỷ USD khối lượng stablecoin), intents (NEAR ~30 tỷ USD tích lũy), privacy (Zcash ~29% shielded), hiệu năng cao (Firedancer, Monad đã mainnet). Còn sớm hoặc mới là benchmark: L1 zkEVM, AI-agent payments (hàng trăm triệu giao dịch nhưng giá trị chỉ vài chục triệu USD), OP_CAT, stablechain mới (dưới 1% thị phần stablecoin).

### Cited Findings

**Đã có số liệu áp dụng đáng kể**
- NEAR Intents: tích lũy ~10 tỷ USD (1/2026) → vượt 20 tỷ USD (3/6/2026) → ~29,3 tỷ USD (9/2026), 842 triệu USD trong 7 ngày — [Coinspeaker](https://www.coinspeaker.com/near-intents-achieves-10b-in-swap-volume-as-industry-support-adoption-grow/amp); [CryptoBriefing](https://cryptobriefing.com/near-intents-20b-transaction-volume/); [Cointelegraph 9/2026](https://cointelegraph.com/news/near-price-surge-intents-zcash-privacy)
- NEAR Q3/2026: khối lượng ~10,4 tỷ USD (+66,8% so với Q2); phí tích lũy >52 triệu USD (phí lũy kế, không phải chỉ của quý) — [Coinfomania](https://coinfomania.com/near-protocol-reports-10-41b-in-q3-2026-volume/); [AltcoinBuzz](https://www.altcoinbuzz.io/near-protocol-q3-2026-on-chain-activity-intents)
- Stellar RWA token hóa: ~3,996 tỷ USD ngày 29/8/2026 (dashboard Dune do Stellar duy trì), từ 868,8 triệu USD cuối 2025 (+~360%) — [Cointelegraph](https://cointelegraph.com/news/stellar-tokenized-rwa-market-nears-4b-after-fourfold-2026-growth); [CryptoBriefing](https://cryptobriefing.com/stellar-tokenized-rwas-4-billion-360-percent/)
- Sui: >1.000 tỷ USD khối lượng stablecoin kể từ tháng 8 (phát biểu của đồng sáng lập Mysten tại Consensus 2026) — [The Block](https://www.theblock.co/post/400396/mysten-labs-abiodun-says-sui-processed-over-1-trillion-in-stablecoin-volume-since-august-as-it-eyes-free-private-payments)
- Zcash shielded: 26,3% → 29,1% trong Q3/2026 (4,42 → 4,94 triệu ZEC); các tracker khác ghi ~31% (giữa 2026) do khác mẫu số — [Blockworks Q3/2026](https://blockworks.com/api/investor-report/zcash-token-holder-report-q3-2026/pdf); [Blockworks Q2/2026](https://blockworks.com/api/investor-report/zcash-token-holder-report-q2-2026/pdf); [Datawallet](https://www.datawallet.com/crypto/zcash-statistics)
- Smart account: >30 triệu (giữa 2026) — [Banxa](https://banxa.com/learn/security-and-self-custody/what-are-passkey-wallets)
- Firedancer, Monad, Tempo, Arc, Plasma, Stable, Citrea, BCH Layla đều đã ở mainnet (xem nguồn ở Câu hỏi 1).

**Còn sớm, số liệu nhỏ hoặc mới là kế hoạch**
- x402: 87% thanh toán có giá trị từ 0,01 cent đến 10 cent (16 tháng tới 9/2026, dữ liệu Chainalysis) — [CryptoSlate](https://cryptoslate.com/tiny-x402-payments-expose-gap-holding-ai-agents-back/)
- TRM Labs: không gì trong giao thức x402 buộc người trả phải là agent; khối lượng thực sự từ agent chỉ khoảng 5.000–11.000 USD/tháng — [TRM Labs](https://www.trmlabs.com/trm-tech-blog/whos-actually-paying-measuring-ai-agent-payments-onchain); [PYMNTS: phần lớn thanh toán x402 không đến từ AI agent](https://www.pymnts.com/?p=4193315)
- Khối lượng điều chỉnh x402 giảm 77% từ đỉnh 11/2025; số giao dịch hồi lên 2,89 triệu vào 5/2026 (nguồn thứ cấp) — [DEV Community](https://dev.to/t49qnsx7qtkpanks/x402-hit-165-million-transactions-heres-what-it-still-cant-do-4f4d)
- Stablechain: Arc, Plasma, Tempo, Stable cộng lại ~2,7 tỷ USD stablecoin (10/2026), dưới 1% của thị trường 307,8 tỷ USD (một nhà cung cấp dữ liệu) — [CryptoRank](https://cryptorank.io/insights/analytics/stablecoin-chain-prospects)
- L1 zkEVM: real-time proving mới là benchmark ngoài chuỗi; chưa vào client sản xuất — [EF blog](https://blog.ethereum.org/2025/12/18/zkevm-security-foundations); [ethereum.org](https://ethereum.org/roadmap/zkevm/)
- OP_CAT: chưa có tham số kích hoạt — [Spark](https://www.spark.money/glossary/op-cat)
- DTCC token hóa cổ phiếu/ETF/trái phiếu Mỹ trên Stellar: mới là kế hoạch, dự kiến H1/2027 — [NewsBTC](https://www.newsbtc.com/news/dtcc-and-stellar-plan-tokenization-link-for-dtc-custodied-assets/)
- Celestia/DA module: dùng ~0,14% dung lượng (10/2026) — [CoinPaprika](https://coinpaprika.com/education/modular-blockchains/)
- Restaking: TVL giảm 64% (2026) — [KuCoin flash](https://www.kucoin.com/news/flash/kraken-redeems-107m-eth-from-eigencloud-as-restaking-tvl-drops-64)

### Inferences
- Thứ tự "độ thật" ước lượng cuối 2026: stablecoin/RWA > intents > privacy > hiệu năng cao (đã chạy, nhưng cạnh tranh gắt) > AA/smart wallet > Bitcoin programmability > L1 zkEVM > AI-agent payments (nhiều giao dịch, ít tiền) > restaking/DA module (đang thoái trào).
- Khối lượng giao dịch (volume) lớn không đồng nghĩa giá trị chảy về token gốc: Stellar RWA tăng 4 lần trong khi XLM giảm (xem Câu hỏi 3).

### Gaps
- Số giao dịch x402 khác nhau tùy phương pháp (Fireblocks, Visa/Artemis, Allium, Chainalysis); không có nguồn đối chiếu chính thức.
- Không có số liệu tổng hợp đáng tin cho thị phần thực của intents so với cầu nối truyền thống.

---

## Câu hỏi 3: Mỗi coin trong danh sách hưởng lợi từ xu hướng phi-lượng-tử nào (kèm bằng chứng)?

### Takeaway
Gắn với xu hướng mạnh nhất có bằng chứng: XLM (stablecoin/RWA), NEAR (intents + privacy + AI agent, có phí thật), ZEC (privacy), SUI (stablecoin + hiệu năng cao), ALGO (x402 + RWA, quy mô nhỏ). TAO gắn với AI phi tập trung nhưng doanh thu còn phụ thuộc trợ cấp. BCH có bằng chứng giao hàng kỹ thuật (CashVM) nhưng chưa có số liệu áp dụng. APT, CKB, IOTX, QRL có liên kết yếu hơn hoặc chủ yếu là kế hoạch. Với token: JST (stablecoin Tron), PYTH (dữ liệu tổ chức + AI agent), ORCA (Solana hiệu năng cao), WAL (lưu trữ dữ liệu AI).

### Cited Findings

**XLM (Stellar): stablecoin, RWA, interop**
- RWA trên Stellar ~3,996 tỷ USD (29/8/2026), +~360% từ đầu năm — [Cointelegraph](https://cointelegraph.com/news/stellar-tokenized-rwa-market-nears-4b-after-fourfold-2026-growth)
- DTCC và Stellar Development Foundation công bố hợp tác ngày 27/5/2026; kế hoạch đưa cổ phiếu, ETF, trái phiếu Kho bạc Mỹ token hóa lên Stellar trong H1/2027. Con số "114 nghìn tỷ USD" là tổng tài sản DTCC lưu ký, không phải lượng sẽ token hóa — [NewsBTC](https://www.newsbtc.com/news/dtcc-and-stellar-plan-tokenization-link-for-dtc-custodied-assets/); [KuCoin flash](https://www.kucoin.com/news/flash/stellar-rwa-market-hits-3-54-billion-dtcc-plans-2027-tokenized-launch)
- Circle CCTP đã chạy trên Stellar — [Cointelegraph](https://cointelegraph.com/news/stellar-tokenized-rwa-market-nears-4b-after-fourfold-2026-growth)
- Điểm yếu: DeFi trên Stellar chỉ ~259 triệu USD dù RWA >3 tỷ; RWA tăng không đồng nghĩa nhu cầu XLM tăng; XLM giảm ~11% từ đầu năm (~0,18 USD lúc bài viết) — [KuCoin flash](https://www.kucoin.com/news/flash/stellar-s-rwa-market-surpasses-3b-defi-activity-remains-at-259m); [crypto.news](https://crypto.news/stellars-3b-rwa-market-faces-a-2m-defi-gap/); [Cointelegraph](https://cointelegraph.com/news/stellar-tokenized-rwa-market-nears-4b-after-fourfold-2026-growth)
- Cạnh tranh: DTCC cũng nằm trong nhóm validator của Arc (Circle) — [Chainstack](https://chainstack.com/stablecoin-l1-comparison/)

**NEAR: intents/chain abstraction, privacy, AI agent**
- Intents: ~29,3 tỷ USD tích lũy (9/2026); Q3/2026 ~10,4 tỷ USD; phí tích lũy >52 triệu USD — [Cointelegraph](https://cointelegraph.com/news/near-price-surge-intents-zcash-privacy); [Coinfomania](https://coinfomania.com/near-protocol-reports-10-41b-in-q3-2026-volume/)
- "Fee switch" của NEAR Intents bật 23/2/2026, phí dùng để mua lại NEAR (nguồn thứ cấp) — [KuCoin flash](https://www.kucoin.com/news/flash/zec-s-surge-sparks-interest-in-near-as-privacy-coin-s-tool-seller)
- Privacy: Confidential Intents (25/2/2026) chạy trên "private shard" — [KuCoin article](https://www.kucoin.com/news/articles/enhancing-cross-chain-privacy-a-deep-dive-into-near-protocol-s-confidential-intents)
- AI agent: NEAR AI tích hợp USDC vào Confidential Intents để agent thanh toán riêng tư trên NEAR AI Agent Market (5/2026), dùng runtime Ironclaw — [NEAR AI blog](https://near.ai/blog/usdc-confidential-intents-private-agent-payments); [The Paypers](https://thepaypers.com/crypto-web3-and-cbdc/news/near-ai-integrates-usdc-for-private-agentic-payments)
- Shade Agent Framework 2.0 (23/2/2026): agent chạy trong TEE, quản lý khóa qua Chain Signatures; lưu ý một trang docs khác ghi Shade Agents "deprecated" — mâu thuẫn — [NEAR docs blog](https://docs.near.org/blog/2026-02-23-shade-agent-framework-2.0.md)
- Liên kết với ZEC: ví Zashi dùng NEAR Intents để swap sang ZEC từ 10/2025; ZEC được cho là chiếm ~40% khối lượng NEAR Intents đầu 9/2026 (một nguồn, chưa xác nhận); nhưng khối lượng qua Zashi giảm từ ~300 triệu USD/ngày (đỉnh 11/2025) xuống ~60 triệu USD/ngày (5/2026) — [KuCoin flash](https://www.kucoin.com/news/flash/zec-s-surge-sparks-interest-in-near-as-privacy-coin-s-tool-seller); [Re7 Research 25/5/2026](https://re7research.substack.com/p/the-weekly-25th-may-2026)

**ZEC (Zcash): privacy**
- Shielded supply 29,1% (4,94 triệu ZEC) cuối Q3/2026 — [Blockworks Q3/2026](https://blockworks.com/api/investor-report/zcash-token-holder-report-q3-2026/pdf); [Messari](https://messari.io/report/zcash-token-holder-report-q3-2026)
- Khối lượng giao dịch quỹ Grayscale Zcash Trust tăng gấp đôi khi shielded supply lập kỷ lục — [The Block](https://www.theblock.co/amp/post/399264/zcash-etf-volume-doubles-zec-shielded-supply-record-highs)
- ~1,5 tỷ USD ZEC tích lũy đã đi qua NEAR Intents không KYC (3/2026; nghiên cứu dạng tài trợ) — [CoinDesk Research](https://www.coindesk.com/research/encryption-supremacy-zcash-and-privacy-in-the-age-of-scale)
- Luận điểm "privacy là moat" của a16z áp dụng trực tiếp cho nhóm chuỗi privacy — [The Block](https://www.theblock.co/post/384590/andreessen-horowitz-crypto-privacy-2026)
- Cạnh tranh: Ethereum có Privacy Cluster và Kohaku; NEAR có Confidential Intents; Sui nhắm thanh toán riêng tư — [EF blog](https://blog.ethereum.org/2025/10/08/privacy-commitment); [The Block](https://www.theblock.co/post/400396/mysten-labs-abiodun-says-sui-processed-over-1-trillion-in-stablecoin-volume-since-august-as-it-eyes-free-private-payments)

**SUI: stablecoin/thanh toán, hiệu năng cao, privacy, lưu trữ (Walrus)**
- >1.000 tỷ USD khối lượng stablecoin kể từ 8/2025 (Consensus 2026) — [The Block](https://www.theblock.co/post/400396/mysten-labs-abiodun-says-sui-processed-over-1-trillion-in-stablecoin-volume-since-august-as-it-eyes-free-private-payments)
- Chuyển stablecoin được hỗ trợ miễn phí ở cấp giao thức từ 5/2026; giá gas tham chiếu giảm ~5 lần (4/2026); >65 tỷ USD chuyển stablecoin miễn phí kể từ 10/6 — [The Defiant](https://thedefiant.io/sui-65-billion-stablecoin-transfers-gasless-fee-removal)
- Nguồn cung stablecoin trên Sui nhỏ: ~537,7 triệu USD (13/11/2026), chủ yếu USDC — [CryptoBriefing](https://cryptobriefing.com/sui-stablecoin-supply-grows-538m-market-decline/)
- Rủi ro: mainnet Sui ngừng vài giờ trong 1/2026 do lệch xử lý đồng thuận giữa validator — [Blockonomi](https://blockonomi.com/beyond-the-price-drop-how-sui-blockchain-kept-building-through-the-market-downturn/)

**APT (Aptos): hiệu năng cao (Block-STM, Raptr), RWA, stablecoin**
- RWA trên Aptos >540 triệu USD (5/3/2026) — [Stocktwits](https://stocktwits.com/news-articles/markets/cryptocurrency/aptos-apt-rwa-exposure-rising/chF0NDCRTuj)
- BUIDL (quỹ BlackRock) trên Aptos: mâu thuẫn ~350 triệu USD (Delphi, không ngày) và ~585 triệu USD (Plisio) — [Delphi Digital](https://members.delphidigital.io/reports/aptos-infrastructure-development-and-ecosystem); [Plisio](https://plisio.net/crypto/aptos)
- Stablecoin ~2 tỷ USD (+~500% so với cùng kỳ, chỉ một nguồn); APT ~0,63 USD, thấp hơn ~97% so với đỉnh — [Plisio](https://plisio.net/crypto/aptos)
- Block-STM thực thi song song, chỉ chạy lại giao dịch xung đột; "Baby Raptr" là thành phần đầu tiên của đồng thuận Raptr vào sản xuất — [Plisio](https://plisio.net/crypto/aptos); [Delphi Digital](https://members.delphidigital.io/reports/aptos-infrastructure-development-and-ecosystem)

**ALGO (Algorand): AI-agent payments (x402), RWA, thanh toán**
- Hỗ trợ x402 hoạt động đầy đủ từ 23/2/2026 — [Algorand blog](https://algorand.co/blog/x402-unlocking-the-agentic-commerce-era); [Algorand: GoPlausible facilitator](https://algorand.co/blog/introducing-the-goplausible-x402-facilitator-payments-and-intelligence-for-agentic-commerce-on-algorand)
- Q3/2026: 1,04 triệu lượt thanh toán x402 thành công qua GoPlausible, tổng 319.000 USD; hoạt động hằng ngày giảm. Đỉnh 40.600 lượt/ngày nhờ cuộc thi dev (không bền vững) — [Blockworks Q3/2026](https://blockworks.com/api/investor-report/algorand-token-holder-report-q3-2026/pdf); [CryptoBriefing](https://cryptobriefing.com/algorand-x402-payments-surge-30x/)
- H1/2026: 3,0 tỷ USD USDC giao dịch (riêng tháng 6: 751 triệu, kỷ lục), nhưng DeFi TVL chỉ 69 triệu USD (−27% trong H1); Enel (Ý) token hóa năng lượng tái tạo trên Algorand — [Blockworks H1/2026](https://blockworks.com/api/investor-report/algorand-token-holder-report-h1-2026/pdf)
- Lộ trình mới nhắm thị trường token hóa 18,9 nghìn tỷ USD (mục tiêu, không phải số đạt được) — [CryptoSlate](https://cryptoslate.com/new-algorand-roadmap-shifts-power-to-users-targets-18-9t-tokenized-market/)

**TAO (Bittensor): AI phi tập trung**
- Halving đầu tiên 12/12/2025: phát hành giảm từ 7.200 xuống 3.600 TAO/ngày — [Fortune](https://fortune.com/2025/12/15/bittensor-halving-price-barry-silbert-decentralized-ai/)
- Doanh thu: ước ~43 triệu USD Q1/2026 từ dịch vụ AI (một nguồn); Artemis ước >17 triệu USD/năm; subnet doanh thu cao nhất (Targon) ~10,4 triệu USD/năm; >120 subnet khác chưa có doanh thu công khai; trợ cấp ~52 triệu USD vượt doanh thu tự nhiên (nguồn thứ cấp, số mâu thuẫn) — [KuCoin flash](https://www.kucoin.com/news/flash/bittensor-faces-valuation-risk-as-52m-subsidies-outpace-organic-revenue); [KuCoin flash](https://www.kucoin.com/news/flash/bittensor-tao-faces-revenue-challenges-amid-high-valuation)
- Taostats (4/2026): 67/128 subnet đốt ≥99% phần thưởng; Covenant (lab vận hành nhiều subnet hàng đầu) rời mạng 4/2026 — [FalconX](https://www.falconx.io/newsroom/state-of-bittensor-subnet-adoption-trends-network-mechanics-and-covenants-departure)
- DCG/Yuma "State of Bittensor" (5/3/2026) nhấn mạnh phát triển subnet — [The Block](https://www.theblock.co/post/392351/dcg-yuma-bittensor-report)

**BCH (Bitcoin Cash): Bitcoin programmability**
- Nâng cấp Layla (15/5/2026) thêm vòng lặp, hàm, bitwise, P2S cho CashVM; client tham chiếu BCHN v29.0.0 — [BCHN spec](https://upgradespecs.bitcoincashnode.org/2026-05-15-upgrade/); [BCHN v29](https://bitcoincashnode.org/de/newsroom/Announcing-Bitcoin-Cash-Node-v29-0-0)
- Ứng dụng đầu tiên công bố trên CashVM mới: ví/vault "Quantumroot" (5/2026; thông cáo quảng bá) — [The Quantum Insider 26/5/2026](https://thequantuminsider.com/2026/05/26/bitcoin-quantumroot-vaults-go-live-on-cashvm-upgrade-unlocks-turing-complete-defi-on-l1-with-cashtokens/)
- Bối cảnh: Bitcoin chính vẫn chưa kích hoạt OP_CAT; BCH đã giao hàng tính năng lập trình mà BTC còn tranh luận — [Spark](https://www.spark.money/glossary/op-cat)

**CKB (Nervos): Bitcoin L2 / BTCFi**
- Chuyển hướng nguồn lực sang Bitcoin L2: RGB++ và Fiber Network (kênh thanh toán kiểu Lightning); Fiber v0.6.0 (12/2025), DAO 1.1 mainnet (2/2026); RGB++ >400 dApp, 662.000 địa chỉ (7/2025) — nguồn thứ cấp, ngày ra mắt Fiber mâu thuẫn — [BlockchainReporter](https://blockchainreporter.net/ckb-price-prediction-is-nervos-network-ready-for-a-bull-run/); [CoinMarketCap AI](https://coinmarketcap.com/cmc-ai/nervos-network/latest-updates)
- CKB ~0,0014 USD, giảm ~96% từ đỉnh (nguồn thứ cấp) — [MEXC](https://www.mexc.com/news/1020895)

**IOTX (IoTeX): DePIN + AI ("Physical Intelligence")**
- IoTeX định vị lại là "hệ sinh thái mở cho Physical Intelligence": ioID (danh tính on-chain cho thiết bị/AI agent), Quicksilver (biến tín hiệu máy thành dữ liệu thời gian thực cho AI), Realms (cơ sở tri thức theo ngành) — [IoTeX blog](https://blog.iotex.io/blog/iotex-announces-ai-expansion-as-the-blockchain-platform-building-an-open-ecosystem-for-physical-intelligence/); [Cointelegraph PR](https://cointelegraph.com/press-releases/iotex-announces-ai-expansion-as-the-open-ecosystem-for-physical-intelligence)
- Quy mô mâu thuẫn: >100 DePIN (IoTeX) so với >400 dự án DePIN kết nối (TokenPost) — [IoTeX blog](https://blog.iotex.io/blog/iotex-announces-ai-expansion-as-the-blockchain-platform-building-an-open-ecosystem-for-physical-intelligence/); [TokenPost](https://www.tokenpost.kr/research/1058)

**QRL: tương thích EVM (ngoài PQ)**
- QRL 2.0 Testnet V2 (31/3/2026) là L1 proof-of-stake với QRVM (fork từ EVM, chạy hợp đồng Hyperion tương thích Solidity); mainnet chờ kiểm toán — [QRL press](https://www.theqrl.org/press/qrl-launches-testnet-v2-for-its-postquantum-evmfriendly-blockchain/)

**Token: JST, PYTH, ORCA, WAL**
- JST (Tron/JustLend): mua lại và đốt theo doanh thu giao thức, 5 đợt: đợt 3 (4/2026) nâng tổng đốt lên 1,36 tỷ JST (13,7% tổng cung); đợt 4 (17/7/2026) ~355 triệu JST (~34,6 triệu USD); đợt 5 (16/10/2026) ~170 triệu JST (~23,5 triệu USD) — [crypto.news](https://crypto.news/justlend-dao-takes-jst-burn-to-13-7-of-supply-with-21-3m-q1-destroy/); [CryptoSlate](https://cryptoslate.com/jst-hits-record-deflationary-milestone-over-355m-tokens-burned-as-justlend-dao-revenue-fuels-value-appreciation/); [KuCoin flash](https://www.kucoin.com/news/flash/jst-completes-third-buyback-and-burn-round-exceeding-21m-in-value-destroyed)
- PYTH: Pyth Pro (dịch vụ dữ liệu thị trường thuê bao cho tổ chức, ra mắt 9/2025) đạt ARR 7,49 triệu USD (7/2026, +22% so với tháng 6), 122 khách doanh nghiệp trả phí; có sản phẩm "Pyth Pro for AI agents"; PYTH Reserve (12/2025) liên kết doanh thu với token — [Solana Compass](https://solanacompass.com/news/pyth-pro-reaches-749m-arr-in-july-with-22-monthly-growth-and-3501-market-feeds); [Pyth blog](https://www.pyth.network/blog/pyth-pro-for-ai-agents-institutional-market-data-for-autonomous-finance); [Business Wire](https://www.businesswire.com/news/home/20251212210849/en/Pyth-Network-Launches-PYTH-Reserve-to-Link-Adoption-and-Network-Value)
- ORCA: DEX lớn nhất Solana theo khối lượng 24h ngày 21/11/2026 (273,4 triệu USD, trước Meteora và Raydium) theo DefiLlama; Solana giữ vị trí số 1 về khối lượng DEX năm quý liên tiếp, thị phần 31% (Q1/2026) — [DefiLlama](https://defillama.com/dexs/chain/solana?groupBy=monthly); [Galaxy Research](https://www.galaxy.com/insights/research/solana-q1-2026-dex-rwa-stablecoins-market-share). Hưởng lợi gián tiếp từ Firedancer/Alpenglow của Solana.
- WAL (Walrus, trên Sui): Allium đưa 65 TB dữ liệu tổ chức lên Walrus (Q1/2026), dữ liệu mã hóa và có thể mua bởi cả người và AI agent; Quilt gộp tới 660 file nhỏ, tiết kiệm cho đối tác >3 triệu WAL; Swarm Network dùng Walrus làm lớp dữ liệu AI kiểm chứng được — [Sui blog](https://www.sui.io/blog/celebrating-walrus-one-year-anniversary)

### Inferences
- Bảng tóm tắt gắn coin ↔ xu hướng (mức bằng chứng: Mạnh = có số liệu áp dụng 2026; Vừa = đã ra mắt nhưng số liệu nhỏ; Yếu = chủ yếu kế hoạch/quảng bá):
  - XLM: stablecoin/RWA (Mạnh), interop CCTP (Vừa); DTCC là kế hoạch 2027.
  - NEAR: intents/chain abstraction (Mạnh, có phí và mua lại), privacy (Vừa), AI agent (Vừa–Yếu).
  - ZEC: privacy (Mạnh), hưởng lợi thêm qua NEAR Intents (Vừa, đang giảm theo Re7).
  - SUI: stablecoin/thanh toán (Mạnh về volume, Yếu về nguồn cung stablecoin), hiệu năng cao (Vừa), privacy (kế hoạch).
  - APT: hiệu năng cao (Vừa), RWA/stablecoin (Vừa, số liệu một nguồn).
  - ALGO: x402/AI agent (Vừa, giá trị rất nhỏ ~0,3 triệu USD/quý), RWA/thanh toán USDC (Vừa).
  - TAO: AI phi tập trung (Vừa; doanh thu thật nhưng nhỏ so với trợ cấp).
  - BCH: Bitcoin programmability (đã giao hàng kỹ thuật; áp dụng chưa có số liệu).
  - CKB: Bitcoin L2/BTCFi (Yếu, nguồn thứ cấp).
  - IOTX: DePIN + AI (Yếu–Vừa, chủ yếu thông cáo).
  - QRL: chỉ có tương thích EVM ở testnet (Yếu).
  - JST: stablecoin trên Tron + mua lại từ doanh thu (Vừa); PYTH: dữ liệu tổ chức/AI agent (Vừa, ARR thật); ORCA: Solana hiệu năng cao (Vừa); WAL: lưu trữ dữ liệu AI (Vừa–Yếu).
- Mô thức chung: nhiều chuỗi có xu hướng mạnh (Stellar RWA, Sui stablecoin) nhưng giá trị không nhất thiết chảy về token gốc; NEAR là trường hợp hiếm có cơ chế phí → mua lại token gắn trực tiếp với xu hướng.
- Stablechain mới (Arc, Tempo) có thể cạnh tranh trực tiếp với XLM, ALGO, SUI trong mảng thanh toán stablecoin, nhất là khi Arc có DTCC, BlackRock, Visa làm validator.

### Gaps
- Không tìm được số USDT trên Tron cuối 2026 có nguồn rõ ràng (một snippet nêu ~83,4 tỷ USD vào 2/2026 nhưng không xác định được URL gốc).
- Không có số liệu doanh thu/khối lượng thực trên CashVM của BCH sau Layla.
- Không có số liệu độc lập về số lượng thiết bị/doanh thu DePIN của IoTeX năm 2026.
- Không có tổng dung lượng lưu trữ Walrus 2026 hay số khách hàng AI đã kiểm chứng.
- Thị phần ORCA trên Solana mâu thuẫn (12–27% tùy nguồn và thời điểm).
- Số liệu Aptos (stablecoin 2 tỷ USD, BUIDL) chỉ có nguồn thứ cấp/mâu thuẫn; cần rwa.xyz hoặc DefiLlama để xác nhận.
- Doanh thu Bittensor có nhiều con số mâu thuẫn (43 triệu USD/quý so với 17 triệu USD/năm); thời điểm halving lần hai cũng mâu thuẫn (cuối 2026–2027 so với 2029).
