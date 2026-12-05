# Nhóm D (L1 nhỏ hơn): INJ, KAVA, ROSE, CELO, MINA, FLOW, CFX, KSM, AR, THETA, HIVE, STEEM, ARDR: chống lượng tử, nguồn cung, hoạt động (tính đến 2026-12-05)

Phương pháp và giới hạn (đọc trước):
- Shell trong phiên này bị chặn tới api.binance.com và api.coingecko.com (proxy trả 403), nên tôi **không** lấy được số liệu trực tiếp cho trạng thái niêm yết Binance hay nguồn cung trên CoinGecko. Số liệu nguồn cung bên dưới lấy từ tài liệu dự án và các trang tổng hợp/tin tức qua tìm kiếm web.
- Ngày commit GitHub đọc từ trang web `github.com/<repo>/commits` qua WebFetch vào 2026-12-05, không dùng API. Mốc 90 ngày là sau ~2026-09-06.
- Không coin nào trong 13 coin này có trong `known_pq.json`.
- Không tải được developers.flow.com và polkadot-fellows.github.io (DNS bị chặn trong phiên này). Phải cho phép các host này thì mới xác minh được tài liệu khóa tài khoản Flow và bản nháp RFC PQ của Polkadot.

## Câu hỏi 1: Mức sẵn sàng chống lượng tử (PQ) của từng coin

### Takeaway
Không coin nào trong 13 coin có chữ ký hậu lượng tử chạy trên mainnet hay testnet. Ứng viên mạnh nhất là **KSM (Kusama)**: hệ sinh thái Polkadot có lộ trình nghiên cứu PQ và một bản nháp RFC "tài khoản PQ lai" (ML-DSA/Falcon ghép với ECC), trong đó Kusama được nêu rõ là nơi thử nghiệm đầu tiên. Đây mới là **roadmap/research-only**. **FLOW** có tài khoản đa khóa và xoay khóa gốc, tức có tính linh hoạt mã hóa (crypto-agility) về mặt kiến trúc, nhưng chưa có kế hoạch PQ nào. **MINA** chỉ có một mục "Quantum Resistance" không kèm chi tiết trên trang roadmap. Tất cả coin còn lại: **none found**.

### Cited Findings
**KSM (Kusama), trạng thái: roadmap / research-only**
- Lộ trình nghiên cứu của Web3 Foundation cho Polkadot và JAM đề xuất thay các thành phần chữ ký và VRF ở tầng đồng thuận và tầng tài khoản, nêu tên Falcon và Dilithium (ML-DSA), và cho rằng các hàm băm đang dùng đã an toàn trước máy tính lượng tử. — [Polkadot Forum: Post Quantum Cryptography Roadmap for Polkadot and JAM](https://forum.polkadot.network/t/post-quantum-cryptography-roadmap-for-polkadot-and-jam/13232)
- Bản nháp RFC (RFC-0000 "pq_accounts") đề xuất **tài khoản PQ lai** ghép sơ đồ PQ với sơ đồ đường cong elliptic. RFC khuyên chưa triển khai lên Polkadot cho tới khi chuẩn rõ ràng, nhưng cho phép **triển khai thử nghiệm trên Kusama và chấp nhận rủi ro phải rollback**. (Nội dung lấy qua tóm tắt tìm kiếm vì không mở trực tiếp được trang này.) — [Polkadot Fellows RFC draft 0000-pq_accounts](https://polkadot-fellows.github.io/RFCs/new/0000-pq_accounts.html)
- Một thread cũ hơn trên diễn đàn (không ghi ngày) đề xuất thử Falcon-512 trong đồng thuận relay chain (GRANDPA trước), có thể thử trên Kusama trước. — [Polkadot Forum: Post-quantum signatures](https://forum.polkadot.network/t/post-quantum-signatures/3456)
- Tin báo chí (tháng 9/2025) cho biết đề xuất JAM của Polkadot phác thảo việc triển khai ML-DSA và Falcon kèm bằng chứng chuyển đổi dựa trên SNARK. — [CryptoSlate](https://cryptoslate.com/ethereums-massive-fee-shock-new-post-quantum-signatures-are-40x-larger-threatening-to-crush-network-throughput-and-user-costs/)
- Không tìm thấy thông báo chính thức nào về việc PQ đã chạy trên Kusama hay Polkadot. — (tổng hợp từ các nguồn trên)

**FLOW, trạng thái: none found (PQ); crypto-agility: có về mặt kiến trúc (tài khoản đa khóa, xoay khóa)**
- Commit trong `onflow/flow-go` ngày 2025-11-25 tên "Disable WebAuthn transaction signature scheme" cho thấy giao thức đã có lớp trừu tượng cho phép bật/tắt từng sơ đồ chữ ký giao dịch. — [GitHub onflow/flow-go commits](https://github.com/onflow/flow-go/commits)
- Một bảng chấm điểm bên thứ ba cho Flow 0 điểm về nghiên cứu và code PQ. Đây không phải nguồn chính thức. — [LayerQu watchlist: Flow](https://layerqu.pages.dev/chains/flow)
- Không tìm thấy FLIP (Flow Improvement Proposal) hay bài blog chính thức nào về PQ. — [kết quả tìm kiếm "Flow FLIP post-quantum", không có kết quả liên quan]

**MINA, trạng thái: roadmap (chỉ có mục ghi chú, không có thiết kế hay mốc thời gian)**
- Trang roadmap của Mina có mục "Quantum Resistance" nhằm làm cho bằng chứng ZK của Mina kháng lượng tử, nhưng không có mốc thời gian hay thiết kế. — [Mina roadmap](https://minaprotocol.com/mina-roadmap)
- o1Labs cho biết roadmap 2025 "không còn phản ánh ưu tiên hiện tại của o1Labs" sau khi Mina Foundation chuyển trách nhiệm vận hành cho o1Labs. — [o1Labs roadmap update](https://www.o1labs.org/blog/roadmap-update)
- Phân tích bên thứ ba: Mina dùng chữ ký Schnorr trên đường cong Pallas và đệ quy Pickles/Kimchi trên chu trình Pasta (IPA, không pairing). Độ an toàn quy về bài toán logarit rời rạc, nên **không** an toàn hậu lượng tử, kể cả bằng chứng chuỗi 22KB. — [LayerQu watchlist: Mina](https://layerqu.pages.dev/chains/mina/)
- CẢNH BÁO: các bài trên Markaicode nói một "bản nâng cấp Mina 2025" đã triển khai Dilithium **không đáng tin**. Không có nguồn chính thức xác nhận, nội dung tự mâu thuẫn và trái với các nguồn khác. Không được dùng. — [Markaicode (không tin cậy)](https://www.markaicode.com/mina-protocol-post-quantum-zk-rollups-2025/)

**AR (Arweave), trạng thái: none found**
- Arweave hiện hỗ trợ khóa RSA (gốc) và **ECDSA secp256k1** (kích hoạt ở hard fork 2.9). Địa chỉ là SHA-256 của khóa công khai với cả hai loại. Cả hai loại khóa này đều không an toàn hậu lượng tử. Việc đã thêm được một loại chữ ký mới qua hard fork cho thấy có thể thay sơ đồ chữ ký, nhưng phải qua hard fork. — [Arweave docs: ECDSA Keys](https://docs.arweave.org/developers/development/overview/ecdsa-keys)
- Không tìm thấy roadmap hay thông báo PQ nào của Arweave. — [tìm kiếm "Arweave post-quantum RSA", không có kết quả liên quan]

**CELO, trạng thái: none found (thừa hưởng lộ trình của Ethereum/OP Stack)**
- Celo chạy như L1 độc lập từ tháng 4/2020 tới tháng 3/2025, rồi chuyển sang **Ethereum L2 trên OP Stack** ở block 31,056,500 (bắt đầu 2025-03-25). — [Celo docs: L2 migration](https://docs.celo.org/specs/l2-migration); [The Block](https://www.theblock.co/post/348146/celo-developers-finalize-ethereum-layer-2-transition-nearly-two-years-after-initial-proposal)
- Không tìm thấy kế hoạch PQ riêng nào của Celo.

**INJ, KAVA, ROSE, CFX, THETA, HIVE, STEEM, ARDR, trạng thái: none found**
- Tìm kiếm có mục tiêu cho Injective, Conflux, Ardor và Hive không cho kết quả nào về chữ ký PQ. — [tìm Injective](https://eprint.iacr.org/2025/1368) (kết quả không liên quan); [tìm Conflux](https://safeheron.com/blog/secure-access-for-conflux/) (không nhắc tới PQ)
- Một bài của Hedera (tháng 4/2026) nói chưa có mạng DLT lớn nào dùng chữ ký truyền thống đã hoàn tất chuyển sang chữ ký hậu lượng tử. — [Hedera blog](https://hedera.com/blog/post-quantum-cryptography-and-blockchain/)

### Inferences
- Xét theo tiêu chí 1, KSM là ứng viên duy nhất có kế hoạch PQ cụ thể và gắn với chính coin đó (thuật toán ML-DSA/Falcon, thiết kế lai, Kusama là mạng thử). Nhưng tôi chưa thấy dấu hiệu nào cho thấy đã có runtime upgrade hay referendum. Nên xếp loại "roadmap".
- FLOW nên được ghi nhận là **có crypto-agility** (tài khoản tách khỏi khóa, đa khóa có trọng số, thu hồi và thêm khóa mà vẫn giữ địa chỉ, cờ bật/tắt từng sơ đồ chữ ký). Về lý thuyết, đây là nền tảng để thêm khóa PQ sau này mà không phải đổi địa chỉ. Nhưng PQ: không có kế hoạch. (Mô hình đa khóa của Flow là kiến thức nền, chưa xác minh được trong phiên này vì developers.flow.com bị chặn. Xem Gaps.)
- Hive, Steem và Ardor có mô hình tài khoản kiểu "authority" hoặc khóa có thể đổi (Hive/Steem có owner/active/posting key đổi được mà không đổi tên tài khoản). Như vậy là có một phần crypto-agility, nhưng đây là suy luận từ kiến trúc, không có nguồn trong phiên này.
- CELO nay là L2 nên khả năng chống lượng tử phụ thuộc vào Ethereum L1 và OP Stack. Không nên xếp CELO vào nhóm "L1".

### Gaps
- Không mở trực tiếp được bản nháp RFC pq_accounts (polkadot-fellows.github.io bị chặn DNS), nên chưa xác minh được ngày, tác giả và trạng thái chính xác.
- Không xác minh được tài liệu tài khoản của Flow (developers.flow.com bị chặn): danh sách thuật toán chữ ký (theo hiểu biết nền là ECDSA P-256 và secp256k1, băm SHA2/SHA3) và cơ chế trọng số khóa.
- Chưa tìm riêng thông tin PQ cho Oasis (ROSE), Kava, Theta, Steem. Hết ngân sách tool trước khi làm được. Các tìm kiếm chung không thấy coin nào trong số này.
- Không có nguồn nào về thảo luận PQ chính thức của Arweave, dù đề bài nói "Arweave đã thảo luận RSA/PQ". Tôi không tìm ra thảo luận đó.

## Câu hỏi 2: Giới hạn nguồn cung và cơ chế lạm phát/giảm phát

### Takeaway
Có hard cap: **AR** (66M, ~99,5% đã lưu hành), **THETA** (1B, cố định, nhưng token gas TFUEL lạm phát), **ROSE** (10B, ~79% lưu hành), **KAVA** (~1,08B, không lạm phát từ 2024-01-01), **CELO** (1B, nay khóa trong bridge L2), **ARDR** (cố định theo hiểu biết nền, chưa có nguồn). Không có cap: **INJ** (lạm phát staking động, có đốt), **MINA** (lạm phát, không cap), **FLOW** (lạm phát staking, có đốt mua lại), **CFX** (lạm phát), **KSM** (không cap, lạm phát cơ bản ~7,82%), **HIVE** (không cap, lạm phát thực tế cao), **STEEM** (không cap, theo hiểu biết nền).

### Cited Findings
**AR (Arweave)**
- Max supply 66M AR theo yellow paper. 55M AR tạo ở genesis (tháng 6/2018), 11M phát dần qua block reward/endowment. — [CoinMarketCap Academy](https://coinmarketcap.com/academy/cs/glossary/ar-token-arweave); [CoinMarketCap](https://coinmarketcap.com/currencies/arweave/)
- Lưu hành ~65,65M AR (~99,5% cap), còn ~350k AR chưa phát. Số liệu từ tổng hợp tìm kiếm, cần kiểm tra lại. — [CoinGecko](https://www.coingecko.com/coins/arweave); [Blockchain.com](https://www.blockchain.com/prices/ar)

**THETA**
- THETA cố định 1B, không phát thêm. Phần thưởng staking trả bằng TFUEL. — [The Block price page](https://www.theblock.co/price/theta-network); [Coinranking](https://coinranking.com/coin/B42IRxNtoYmwK+thetanetwork-theta/about)
- TFUEL lạm phát không cap (8.600 TFUEL mỗi 100 block), có đốt phí nhưng nhỏ. — [Phemex Academy](https://phemex.com/academy/what-is-theta-fuel-tfuel); [CoinDesk](https://www.coindesk.com/price/theta-network)

**ROSE (Oasis)**
- Cap cố định 10B ROSE. — [Oasis docs: token metrics](https://docs.oasis.io/general/oasis-network/token-metrics-and-distribution)
- Lưu hành ~7,93B (tức ~79%, Bybit 2026-07-22). Coinbase US ghi ~8,04B. Lịch phát hành kéo dài tới tháng 11/2030. — [Bybit](https://www.bybit.com/en/price/oasis-network/); [Coinbase](https://www.coinbase.com/price/oasis)

**KAVA**
- Bản nâng cấp Kava 15 đưa lạm phát về 0 từ block cuối năm 2023. Không phát thêm, chỉ có thể đốt. — [Kava news: Kava 15 Zero Inflation](https://kava.io/news/kava-15-kava-zero-inflation)
- Cap ~1.082.862.470 KAVA (Reflexivity) hoặc ~1.082.853.067 đã mint (tracker). APR staking giảm từ 24,5% xuống 7,75%. — [Reflexivity Research](https://reflexivityresearch.com/paid-reports/kava-reduces-inflation-rate-to-0); [Everstake](https://everstake.one/blog/kavas-transition-to-a-zero-inflation-token-model)

**CELO**
- Khi chuyển sang L2, toàn bộ tổng cung 1 tỷ CELO được phân bổ vào hợp đồng bridge trên Ethereum L1, và `totalSupply` trả về 1B. Phần thưởng staking chuyển sang phân phối bằng smart contract. — [Celo docs: L2 migration](https://docs.celo.org/specs/l2-migration)
- Có nhắc tới tokenomics "Great Celo Halvening" nhưng chỉ ở dạng "đang triển khai", chưa xác minh chi tiết. — (tóm tắt tìm kiếm, cùng nguồn docs Celo)

**INJ (Injective)**
- IIP-617 "Supply Squeeze" thông qua tháng 1/2026 (~99,9% phiếu), nhằm tăng gấp đôi tốc độ giảm cung: Community BuyBack hằng tháng cộng burn auction (60% phí sàn/dApp). — [Cryptonomist 2026-01-20](https://en.cryptonomist.ch/2026/01/20/injective-launches-the-inj-supply-squeeze-doubling-the-tokens-deflation); [Injective blog: 2026 buy back guide](https://injective.com/blog/2026-injective-community-buy-back-guide)
- Đợt mua lại lớn nhất (tháng 6/2026) dùng hơn 315.000 USD doanh thu giao thức để mua và đốt INJ. — [KuCoin news](https://www.kucoin.com/news/articles/significant-overhaul-of-injective-economic-model-deep-analysis-of-the-inj-2026-supply-squeeze-proposal)
- Phân tích độc lập (tháng 7/2026, blog cá nhân, độ tin cậy thấp): trong 90 ngày phát mới ~1,19M INJ, chỉ đốt ~0,15M INJ, tức **vẫn lạm phát ròng**, và không có cap. Mâu thuẫn với thông điệp "giảm phát" của dự án. — [DEV.to](https://dev.to/mrnasdog/inj-inflation-analysis-july-2026-the-weekly-burn-now-edges-out-the-staking-mint-3pll)

**MINA**
- MINA là tiền lạm phát, không cap. Lạm phát 12% năm đầu, giảm dần về 7% ở trạng thái ổn định (trang cập nhật 2024-05-06, đã cũ). — [Mina blog: token distribution and supply](https://minaprotocol.com/blog/mina-token-distribution-and-supply)
- Báo cáo tokenomics do Mina Foundation thuê có phân tích các phương án thay đổi lạm phát (phải qua MIP). Chưa xác định được MIP nào đã thông qua. — [Final Mina Tokenomics Report](https://minaprotocol.com/wp-content/uploads/Final-Mina-Tokenomics-Report.pdf)

**FLOW**
- Flow Foundation đốt vĩnh viễn 50.343.896,87 FLOW (~3% tổng cung) ngày 2026-02-23, mua trên thị trường từ 2025-12-27 tới 2026-02-22, và cam kết mua thêm ít nhất 50M FLOW. — [Flow blog: a commitment to FLOW](https://flow.com/post/flow-foundation-a-commitment-to-flow); [NCFA](https://ncfacanada.org/flow-burns-50m-tokens-and-commits-to-buy-50m-more/)
- Staking ~9% APY giữ nguyên. Roadmap dự kiến giảm phát ròng khi đạt 250 TPS liên tục. Cung không cap, genesis 1,25B, đã mở khóa ~1,67B, dự kiến ~1,97B vào 2035 (Tokenomist, tháng 11/2026). — [Flow blog](https://flow.com/post/flow-foundation-a-commitment-to-flow); [Tokenomist](https://tokenomist.ai/flow/burn)

**CFX (Conflux)**
- Tài liệu chính thức: có lạm phát vốn có (phát hành PoW/PoS), không định nghĩa max supply. Tham số có thể chỉnh bằng bỏ phiếu on-chain. — [Conflux docs: economics](https://doc.confluxnetwork.org/docs/general/conflux-basics/economics); [Tokenradar](https://tokenradar.ai/tokens/conflux/tokenomics)

**KSM (Kusama)**
- Không có cap. Referendum 627 (giảm lạm phát cơ bản từ 7,82% xuống 5% và đốt phí/kho bạc) **bị bác** (~28% đồng ý / 72% phản đối). KIRA (ref 560) cũng thất bại. Polkadot (DOT) đã áp cap 2,1B nhưng Kusama thì không. — [Kusama Subsquare ref 627](https://kusama.subsquare.io/referenda/627); [Kusama ref 560](https://kusama.subsquare.io/referenda/560); [Polkadot Digest 27/1/2026](https://forum.polkadot.network/t/polkadot-digest-27-january-2026/16844)
- Có một đề xuất "Hard Pressure Capped & Stepped Supply Schedule" (ref 596). Chưa xác định được kết quả. — [Kusama Polkassembly ref 596](https://kusama.polkassembly.io/referenda/596)

**HIVE**
- Lạm phát theo lịch giảm 0,01% mỗi 250.000 block (~0,5%/năm) tới sàn 0,95%. Nhưng lạm phát thực tế năm 2026 ~18% tính đến giữa năm (so với dự kiến 5,2%), chủ yếu do chuyển đổi HBD sang HIVE (blog cộng đồng). — [hive.blog @dalz: Hive inflation May 2026](https://hive.blog/hive-133987/@dalz/hive-inflation-for-may-2026-or-still-running-hot)
- Đã phát hành ~594,5M HIVE (2026-11-06), không có max. — [CoinGecko HIVE](https://www.coingecko.com/fi/coins/hive)

**STEEM, ARDR**
- Không tìm được nguồn trong phiên này. Xem Gaps.

### Inferences
- Coin đạt "nguồn cung giới hạn kiểu Bitcoin" rõ nhất: AR (đã gần đủ cap), THETA (cố định tuyệt đối, nhưng gas token tách riêng và lạm phát), KAVA (cố định từ 2024, chỉ đốt), ROSE (cap 10B, còn ~21% chưa mở khóa nên có áp lực bán tới 2030), CELO (cap 1B nhưng nay là L2).
- INJ dù quảng bá "giảm phát" nhưng có thể vẫn lạm phát ròng khi doanh thu thấp. Không nên coi là "nguồn cung giới hạn".
- KSM, MINA, CFX, HIVE, FLOW, STEEM không đạt tiêu chí 2.

### Gaps
- Không có số liệu CoinGecko trực tiếp (API bị chặn). Phần trăm lưu hành lấy từ các trang tổng hợp, mốc thời gian khác nhau.
- ARDR: theo hiểu biết nền, tổng cung cố định ~998,999,495 ARDR (genesis 2016, không lạm phát), nhưng **chưa tìm được nguồn trong phiên này**.
- STEEM: theo hiểu biết nền, lạm phát không cap (cơ chế tương tự Hive trước khi tách nhánh), **chưa có nguồn**.
- Chưa có số lưu hành cụ thể cho THETA, KAVA, CELO, MINA, CFX, KSM.
- Chưa xác định được kết quả ref 596 của Kusama và chi tiết "Celo Halvening".

## Câu hỏi 3: Hoạt động GitHub (commit sau ~2026-09-06)

### Takeaway
11/13 dự án có commit công khai trong 90 ngày qua. **STEEM** không đạt: repo `steemit/steem` có commit cuối 2025-04-23. **INJ** là trường hợp đặc biệt: repo `injective-core` công khai ghi "từ 09-09-2026 mã nguồn là riêng tư", note cuối ngày 2026-09-14, nên không thể kiểm chứng hoạt động công khai. THETA chỉ vừa sát ngưỡng (2026-09-17). **ARDR** chưa kiểm tra (mã nằm trên GitLab/Jelurida).

### Cited Findings
| Coin | Repo | Commit mới nhất quan sát được | Nguồn |
|---|---|---|---|
| MINA | MinaProtocol/mina | 2026-12-04 (PR #19980) | [commits](https://github.com/MinaProtocol/mina/commits) |
| ROSE | oasisprotocol/oasis-core | 2026-12-04 (PR #6671, sửa tính gas roothash) | [commits](https://github.com/oasisprotocol/oasis-core/commits) |
| KSM | polkadot-fellows/runtimes | 2026-12-04 ("[AHMv2] TI Correction stage #1364"); 2026-11-13 "Polkadot & Kusama: remove ElectionProviderMultiPhase #1313" | [commits](https://github.com/polkadot-fellows/runtimes/commits) |
| CELO | celo-org/optimism (nhánh celo-rebase-19) | 2026-12-04 ("op-node: enable CGTv2 activation on Chaos #596") | [commits](https://github.com/celo-org/optimism/commits) |
| KAVA | Kava-Labs/kava | 2026-12-03 (CI #2103); 2026-11-28 khôi phục baseline v0.28.2 (#2085) | [commits](https://github.com/Kava-Labs/kava/commits) |
| HIVE | openhive-network/hive | 2026-12-03 ("Release hived 1.28.10"; merge bản vá bảo mật "hive-security!T109 (confidential)") | [commits](https://github.com/openhive-network/hive/commits) |
| FLOW | onflow/flow-go | 2026-12-01 (PR #8722); 2026-11-25 "Disable WebAuthn transaction signature scheme" | [commits](https://github.com/onflow/flow-go/commits) |
| CFX | Conflux-Chain/conflux-rust | 2026-11-26 (PR #3634, CI) | [commits](https://github.com/Conflux-Chain/conflux-rust/commits) |
| AR | ArweaveTeam/arweave | 2026-11-25 (PR #1715) | [commits](https://github.com/ArweaveTeam/arweave/commits) |
| THETA | thetatoken/theta-protocol-ledger | 2026-09-17 (PR #231 "security/p2p-frame-limits") | [commits](https://github.com/thetatoken/theta-protocol-ledger/commits) |
| INJ | InjectiveFoundation/injective-core | 2026-09-14: "NOTE: starting from 09-09-2026 source code is private"; trước đó 2026-06-27 và 2026-03-01 ("fully deprecate master branch") | [commits](https://github.com/InjectiveFoundation/injective-core/commits) |
| STEEM | steemit/steem | 2025-04-23 ("decrease fullnode p2p log output"), **quá 90 ngày** | [commits](https://github.com/steemit/steem/commits) |
| ARDR | (Jelurida, GitLab) | Chưa kiểm tra | — |

- Đường dẫn `InjectiveLabs/injective-core` trả về 404. Repo đã chuyển sang `InjectiveFoundation`. — [GitHub 404](https://github.com/InjectiveLabs/injective-core/commits)

### Inferences
- Với công cụ quét trong `steps/s4` (GitHub, 90 ngày): INJ có thể vẫn "đạt" nếu công cụ nhìn ngày push (2026-09-14 nằm trong 90 ngày), nhưng nội dung chỉ là note thông báo đóng mã. Tới khoảng giữa tháng 12/2026, INJ sẽ rớt khỏi cửa sổ 90 ngày. Việc **đóng mã nguồn** cũng là rủi ro về tính minh bạch đối với một L1.
- THETA sát ngưỡng (2026-09-17). Sau ~2026-12-16 sẽ trượt nếu không có commit mới.
- STEEM nhiều khả năng đã ngừng phát triển (ít nhất là repo chính trên GitHub).

### Gaps
- ARDR: mã Ardor do Jelurida phát hành (thường trên GitLab hoặc bitbucket), chưa kiểm tra.
- STEEM: có thể việc phát triển đã chuyển sang repo hoặc org khác (ví dụ steemit/steem-js hay một fork của cộng đồng). Chưa kiểm tra.
- INJ: không xác định được liệu có repo công khai nào khác (ví dụ các nhánh `release/*`) còn được cập nhật hay không.

## Câu hỏi 4: Trạng thái niêm yết spot trên Binance và rủi ro

### Takeaway
**ARDR đã bị Binance hủy niêm yết** (ngừng giao dịch spot 2026-07-10), nên phải loại khỏi danh sách coin "đang giao dịch spot". HIVE và STEEM chỉ bị gỡ cặp USDC (2026-08-21), token vẫn còn niêm yết. Các coin còn lại chưa xác minh trực tiếp được (API Binance bị chặn), và không thấy coin nào trong các danh sách Monitoring Tag 2026 tìm được.

### Cited Findings
- Binance hủy niêm yết ALCX, ARDR, NFP, POND: dừng giao dịch spot 2026-07-10, rút tiền tới 2026-09-09. — [Crypto Briefing](https://cryptobriefing.com/binance-delist-alcx-ardr-nfp-pond/); [BeInCrypto](https://beincrypto.com/binance-delisting-alcx-nfp-pond/)
- Binance gỡ các cặp HIVE/USDC và STEEM/USDC lúc 2026-08-21 03:00 UTC. Đây là thay đổi ở cấp cặp giao dịch, HIVE và STEEM vẫn niêm yết qua các cặp khác. — [CoinStats news](https://coinstats.app/news/09a667157ee7a4892293fdecd77ab5d6baaec10c35f0aaa101c2d6ba2225aabd_Binance-Delisting-News-Seven-Spot-Trading-Pairs-Officially-Removed)
- Các đợt mở rộng Monitoring Tag năm 2026 tìm được (14/4, 30/4, 22/5, 18/6, 3/7, 24/7) không có coin nào trong nhóm này. — [Crypto Briefing 2026-07-03](https://cryptobriefing.com/binance-monitoring-tag-aeur-pyr-scrt-vanry/); [FX News Group](https://fxnewsgroup.com/forex-news/cryptocurrency/binance-to-extend-monitoring-tag-to-alcx-cookie-dodo-epic-hei-hft-storj-syn-tlm/)

**Rủi ro đáng chú ý theo từng coin**
- INJ: đóng mã nguồn lõi từ 2026-09-09; "giảm phát" phụ thuộc doanh thu, có thể vẫn lạm phát ròng. — [GitHub](https://github.com/InjectiveFoundation/injective-core/commits); [DEV.to](https://dev.to/mrnasdog/inj-inflation-analysis-july-2026-the-weekly-burn-now-edges-out-the-staking-mint-3pll)
- CELO: không còn là L1. Bảo mật phụ thuộc Ethereum và OP Stack. — [Celo docs](https://docs.celo.org/specs/l2-migration)
- KSM: không cap, các đề xuất giảm lạm phát liên tục bị bác. — [ref 627](https://kusama.subsquare.io/referenda/627)
- HIVE: lạm phát thực tế cao hơn nhiều so với lịch do chuyển đổi HBD. — [hive.blog @dalz](https://hive.blog/hive-133987/@dalz/hive-inflation-for-may-2026-or-still-running-hot)
- ROSE: còn ~21% cung chưa mở khóa tới 2030. — [Bybit](https://www.bybit.com/en/price/oasis-network/)
- MINA: o1Labs nói roadmap cũ không còn là ưu tiên, nên mục PQ không chắc được thực hiện. — [o1Labs](https://www.o1labs.org/blog/roadmap-update)
- THETA: TFUEL (gas) lạm phát không cap. — [Phemex](https://phemex.com/academy/what-is-theta-fuel-tfuel)
- STEEM: repo chính không hoạt động từ tháng 4/2025. — [GitHub](https://github.com/steemit/steem/commits)
- ARDR: đã rời Binance. — [Crypto Briefing](https://cryptobriefing.com/binance-delist-alcx-ardr-nfp-pond/)

### Inferences
Xếp hạng sơ bộ theo cả 3 tiêu chí:
1. **AR**: cap gần đủ, phát triển tích cực, nhưng PQ: none.
2. **KAVA, ROSE, THETA**: có cap và hoạt động tốt, PQ: none.
3. **KSM**: PQ tốt nhất nhóm (roadmap, Kusama là mạng thử), hoạt động mạnh, nhưng không có cap.
4. **FLOW**: có crypto-agility và hoạt động, nhưng không cap.
5. Các coin còn lại yếu hơn. CELO nên đánh dấu "không còn L1". ARDR loại vì đã hủy niêm yết.

Không coin nào đạt cả 3 tiêu chí một cách chặt chẽ.

### Gaps
- Không xác minh trực tiếp được trạng thái niêm yết qua `exchangeInfo` (api.binance.com bị chặn trong phiên này). Cần chạy `python run.py` (bước s1) để xác nhận.
- Không chắc danh sách Monitoring Tag sau 2026-07-24 đầy đủ. Một bài của Binance ghi ngày "04-09-2026" (có thể là 4/9 hoặc 9/4) với AVA, GNS, SCR, TOWNS, không liên quan tới nhóm này.
- Chưa thấy thông tin Binance về KAVA.

## Câu hỏi 5 (mở rộng tiêu chí 3 theo yêu cầu người dùng): Dự án còn "sống" thật không và cộng đồng đánh giá thế nào (2025–2026)

### Takeaway
Còn sống rõ (ra bản nâng cấp mainnet năm 2025–2026 kèm dữ liệu sử dụng): **CELO** (L2, ~600–840 nghìn DAU nhờ MiniPay), **MINA** (Mesa lên mainnet 2026-09-03), **INJ** (Vulcan, IIP-677, Veyra năm 2026), **FLOW** (Forte; nhưng bị khai thác 3,9 triệu USD ngày 27/12/2025), **HIVE** (HF28 tháng 11/2025), **AR** (AO mainnet 2/2025), **CFX** (Conflux 3.0 và stablecoin AxCNH năm 2025), **ARDR** (hard fork chuyển Nxt 1/2/2026, nhưng đã bị Binance hủy niêm yết). Có tín hiệu suy yếu hoặc báo động: **STEEM** (lõi không có bản phát hành lớn nào từ giữa 2020), **THETA** (vụ kiện người tố giác cáo buộc gian lận, 12/2025), **KSM** (bị gỡ margin/futures, tin đồn sáp nhập vào Polkadot), **ROSE** (tự thừa nhận thiếu ứng dụng đột phá, TVL DeFi rất nhỏ), **KAVA** (chủ yếu tin AI/roadmap, nguồn yếu). Không tìm được số lượng dev theo chuỗi trong báo cáo Electric Capital cho các coin này.

### Cited Findings
**Bối cảnh chung**
- Báo cáo Electric Capital 2025 (tháng 1–9/2025) chỉ nêu các hệ lớn (Ethereum 31.869 dev hoạt động, Solana 17.708, Bitcoin 11.036). Polkadot được nhắc là "hệ sinh thái hoạt động" nhưng không có số liệu riêng cho KSM, FLOW, MINA, INJ trong kết quả tìm được. — [Cointelegraph](https://cointelegraph.com/news/ethereum-attracted-16k-new-developers-9-months); [Developer Report](https://www.developerreport.com/developer-report)

**INJ**
- Năm 2026 có nhiều bản nâng cấp: IIP-619 (2/2026, mở rộng EVM), Vulcan (6/2026, oracle cho RWA/stablecoin), IIP-677 v1.20.3 (2026-07-29, 72% đồng thuận), Veyra (công bố 25/11/2026, hạ tầng RWA cho tổ chức). — [crypto.news](https://crypto.news/injective-activates-veyra-upgrade-to-expand-institutional-rwa-infrastructure); [FXStreet](https://www.fxstreet.com/cryptocurrencies/news/injective-token-surges-over-13-following-the-approval-of-the-mainnet-upgrade-proposal-202602190524); [DEXTools](https://www.dextools.io/news/injective-vulcan-mainnet-upgrade-oracle-rwa-june-2026-ja)
- Tâm lý: lẫn lộn. Giá kẹt ở vùng 3–5 USD gần cả năm 2026 khiến một số người cho rằng phát triển đã chậm lại. Cộng thêm việc đóng mã nguồn lõi từ 9/2026 (xem Câu hỏi 3). — [Coinpedia](https://coinpedia.org/news/inj-price-stays-quiet-as-injective-pushes-major-interoperability-upgrade/)

**KAVA**
- Roadmap 2026 (công bố 2/3/2026): thanh khoản USDT, sản phẩm tài chính token hóa, hạ tầng AI. Kava AI ra mắt trên BNB Chain. — [OurCryptoTalk](https://ourcryptotalk.com/news/kava-2026-roadmap-usdt-rwa-ai-expansion); [AlexaBlockchain](https://alexablockchain.com/kava-ai-launches-on-bnb-chain/)
- Cờ đỏ chưa xác minh: theo một trang AI của CMC, Bitfinex đã hủy niêm yết KAVA (23/6/2026). Repo vẫn có commit tháng 11–12/2026. — [CoinMarketCap AI (cs)](https://coinmarketcap.com/cs/cmc-ai/kava/latest-updates/)
- Tâm lý: trung tính/yếu. Ít báo chí uy tín đưa tin, phần lớn là các bản tóm tắt do AI viết.

**ROSE (Oasis)**
- ROFL (tính toán off-chain có thể kiểm chứng, nhắm tới AI) lên mainnet tháng 7/2025. Các mốc 2026 (chợ ứng dụng ROFL, hỗ trợ GPU TEE) chưa được xác nhận là đã hoàn thành. — [Coin Edition](https://coinedition.com/prediccion-de-precios-oasis-2026-rofl-trustless-aws-y-franklin-templeton-pilot-target-004-006/); [CoinMarketCap AI (de)](https://coinmarketcap.com/de/cmc-ai/oasis-network/latest-updates/)
- Tháng 4/2026, foundation thừa nhận "mảnh ghép còn thiếu là một ứng dụng đột phá cho người dùng phổ thông" và chuyển sang tự xây sản phẩm. TVL DeFi trên Sapphire dưới 1 triệu USD (DeFiLlama, 5/2026). — [Securities.io](https://www.securities.io/de/investing-in-the-oasis-network/); [Yellow.com (ko)](https://yellow.com/ko/asset/rose)
- Tâm lý: lẫn lộn. Công nghệ bảo mật dữ liệu được đánh giá cao nhưng người dùng ít.

**CELO**
- Hoạt động sử dụng mạnh nhất nhóm: DAU đỉnh 840 nghìn (3/2026), hơn 700 nghìn DAU (cập nhật MiniPay Q1/2026), hơn 16 triệu ví MiniPay được kích hoạt, hơn 470 triệu giao dịch, hơn 65 tỷ USD khối lượng stablecoin kể từ khi chuyển sang L2. Số liệu do dự án và đối tác tự báo cáo. — [Celo Forum: MiniPay Update Q1 2026](https://forum.celo.org/t/minipay-update-q1-2026/13273); [growthepie: Celo L2 Anniversary](https://api.growthepie.com/v1/quick-bites/celo-l2-anniversary/Celo%20L2%20Anniversary.pdf); [FF News](https://ffnews.com/news/celo-goes-live-on-bridge-bringing-one-of-cryptos-most-active-stablecoin-networks-to-the-stripe-owned-platform)
- Tâm lý: tích cực về mức sử dụng thực (stablecoin ở thị trường mới nổi), nhưng token CELO không còn là tài sản L1. — [Celo newsletter 2025 recap](https://newsletter.celo.org/p/2025-recap-while-crypto-talked-celo-delivered)

**MINA**
- Bản nâng cấp Mesa (4 MIP) được cộng đồng bỏ phiếu thông qua (12/2025), devnet 2026-08-19, **mainnet 2026-09-03**. Tức roadmap có được giao, dù chậm so với kế hoạch. — [Mina docs: Mesa](https://docs.minaprotocol.com/network-upgrades/mesa); [Mina blog: Road to Mesa](https://minaprotocol.com/blog/road-to-mesa-feb-2026)
- Mina Foundation đã giao trách nhiệm vận hành cho o1Labs, và o1Labs nói roadmap 2025 không còn phản ánh ưu tiên. Đây là thay đổi về tổ chức cần theo dõi. — [o1Labs](https://www.o1labs.org/blog/roadmap-update)
- Tâm lý: lẫn lộn. Công nghệ ZK được tôn trọng nhưng hệ sinh thái nhỏ.

**FLOW**
- Bản nâng cấp Forte (Actions/Agents) đã lên mainnet (mục tiêu 22/10/2025). — [Flow: Forte](https://flow.com/forte)
- **Sự cố lớn**: ngày 27/12/2025 bị khai thác 3,9 triệu USD do lỗi runtime Cadence cho phép nhân bản token. Mạng phải dừng, giá FLOW giảm hơn 40%. Kế hoạch rollback gây tranh cãi vì "đánh úp" đối tác nên đã bị hủy. Dịch vụ cho người dùng HTX khôi phục 11/2/2026. — [Flow post-mortem](https://flow.com/post/dec-27-technical-post-mortem); [The Block (giá giảm 40%)](https://www.theblock.co/post/383796/flow-blockchain-probes-security-incident-as-flow-token-plunges-over-40); [The Block (rollback)](https://www.theblock.co/post/383808/flows-controversial-planned-rollback-to-undo-3-9-million-exploit-blindsided-some-partners); [Flow/HTX](https://flow.com/post/flow-and-htx-confirm-full-protection-of-user-assets-restore-full-flow-services-following-security-resolution)
- Phản ứng sau sự cố: Foundation mua lại và đốt 50 triệu FLOW (2/2026). — [Flow blog](https://flow.com/post/flow-foundation-a-commitment-to-flow)
- Tâm lý: tiêu cực sau sự cố và tranh cãi về rollback (vấn đề phi tập trung), có phục hồi một phần nhờ buyback.

**CFX (Conflux)**
- Conflux 3.0 (dự kiến 8/2025, hơn 15.000 TPS, gọi agent AI on-chain) và stablecoin nhân dân tệ offshore AxCNH (AnchorX, phục vụ thanh toán Vành đai và Con đường). CFX tăng ~57% khi công bố. — [Cointelegraph](https://cointelegraph.com/news/conflux-launches-yuan-stablecoin-and-blockchain-upgrade); [The Block](https://www.theblock.co/post/363545/conflux-plans-offshore-yuan-stablecoin); [CoinMarketCap Academy](https://coinmarketcap.com/academy/article/stablecoin-news-cfx-surges-57percent-on-offshore-yuan-stablecoin-and-conflux-30-upgrade-plans)
- Không tìm được tin năm 2026. Tâm lý: tích cực theo chủ đề ("chuỗi tuân thủ quy định của Trung Quốc"), nhưng phụ thuộc chính sách.

**KSM (Kusama)**
- Chương trình Kusama Vision (Web3 Foundation cam kết 10 triệu DOT từ 7/2025) bắt đầu từ 1/2026, tài trợ ZK, proof-of-personhood, nghệ thuật. — [Polkadot Digest 14/1/2026](https://forum.polkadot.network/t/polkadot-digest-14-january-2026/16696)
- Cờ đỏ: Binance và KuCoin gỡ KSM khỏi margin/futures (1/2026). Có tin đồn chưa xác nhận về việc sáp nhập Kusama vào Polkadot (4/2026). — [CoinMarketCap AI: Kusama](https://coinmarketcap.com/cmc-ai/kusama/latest-updates)
- Tâm lý: lẫn lộn hoặc tiêu cực về token (lạm phát cao, đề xuất giảm lạm phát bị bác), nhưng vẫn có chỗ đứng là mạng thử nghiệm của Polkadot.

**AR (Arweave)**
- AO mainnet ra mắt 2025-02-08 cùng token AO. Có hơn 700 triệu USD tài sản được bridge trước. — [The Block](https://www.theblock.co/post/339450/arweaves-computing-platform-ao-goes-live-on-mainnet)
- Các tin năm 2026 (bundler HyperBEAM từ 2/2026, Permaweb Names 1/6/2026, lưu trữ dữ liệu y tế/DNA) chỉ có nguồn tổng hợp, chưa xác minh. — [CoinMarketCap AI (it)](https://coinmarketcap.com/it/cmc-ai/arweave/latest-updates/); [KuCoin](https://www.kucoin.com/knowledge-base/Concepts/what-is-arweave-ar)
- Tâm lý: tích cực về công nghệ (lưu trữ vĩnh viễn, gần như độc quyền ngách), nhưng token AO tách riêng có thể làm loãng câu chuyện giá trị của AR. (Đây là suy luận.)

**THETA**
- **Tranh cãi**: tháng 12/2025, hai cựu lãnh đạo (Jerry Kowal, Andrea Berry) kiện Theta Labs, công ty mẹ Sliver VR và CEO Mitch Liu, cáo buộc thao túng thị trường, pump-and-dump và quảng bá sai về các quan hệ đối tác (kể cả Google). Theta Labs bác bỏ, chưa có phán quyết. — [Bloomberg Law](https://news.bloomberglaw.com/litigation/crypto-company-theta-labs-sued-by-former-employees-over-fraud); [Decrypt](https://decrypt.co/352671/former-theta-executives-accuse-crypto-firms-ceo-fraud-retaliation)
- EdgeCloud (đám mây GPU lai) có nâng cấp lên H200 (12/2025). Commit cuối của repo ledger là 2026-09-17. — [Yahoo Finance](https://finance.yahoo.com/news/former-theta-executives-accuse-crypto-045510956.html)
- Tâm lý: tiêu cực (vụ kiện cộng với giá giảm sâu).

**HIVE**
- HF28 ngày 19/11/2025 (tối ưu hóa và tiện ích). Bản hived 1.28.10 phát hành 3/12/2026. Roadmap Q3/2026 tập trung phân phối node. — [Hive 2025 recap](https://hive.blog/happynewyear2026/@hiveio/hive-reflects-on-2025-a-year-of-relentless-building); [hive.io roadmap](https://hive.io/roadmap)
- HIVE chạm đáy lịch sử (một thread cộng đồng có 164 bình luận). Lượng người chơi Splinterlands giảm mạnh (6/2026, không có số liệu cụ thể). — [HiveToday #86](https://hive.blog/86/@hivetoday/86); [Publish0x](https://www.publish0x.com/cryptominute/how-is-player-activity-in-splinterlands-xgnzdvk)
- Tâm lý: cộng đồng nhỏ nhưng trung thành và tự quản tốt (không có công ty đứng sau). Thị trường thì tiêu cực (ATL, lạm phát thực tế cao).

**STEEM**
- Lõi blockchain "không có bản phát hành lớn nào kể từ giữa 2020" (CMC AI, 4/2026). Hoạt động chủ yếu đến từ các cuộc thi và chương trình curator. — [CoinMarketCap AI: Steem](https://coinmarketcap.com/cmc-ai/steem/latest-updates/)
- Lịch sử: Justin Sun/Tron mua Steemit đầu năm 2020, đội dev gốc rời đi, cộng đồng hard fork sang Hive. Hoạt động người dùng giảm dần, chỉ còn trụ ở châu Phi (TechCabal 7/2025). — [The Block](https://www.theblock.co/amp/post/59079/steem-community-plans-hard-fork-to-expel-justin-suns-steemit); [TechCabal](https://techcabal.com/2025/07/25/steemit-crypto-adoption-in-africa/)
- Tâm lý: tiêu cực (tập trung quyền lực, không phát triển).

**ARDR**
- Phát triển vẫn tiếp tục: Ardor v2.6.0 hard fork ngày 2026-02-01 đưa Nxt thành child chain. Có v2.6.1 và v2.6.2 (bản vá bắt buộc) và block explorer chính thức (3/2026). — [Jelurida press](https://www.jelurida.com/press?page=1)
- Binance công bố hủy niêm yết ngày 26/6/2026, giá giảm ~8%. — [COINOTAG](https://en.coinotag.com/binance-delist-ardor-ardr-july-10-four-token-purge)
- Tâm lý: tiêu cực về thị trường (mất sàn lớn), cộng đồng rất nhỏ.

### Inferences
- Theo tiêu chí "còn sống thật" (không chỉ có commit): CELO > MINA ≈ INJ ≈ HIVE ≈ AR > FLOW (sống nhưng tổn thương uy tín) ≈ CFX > ROSE ≈ KAVA > KSM (tương lai bất định) > THETA (rủi ro pháp lý) > ARDR (sống nhưng rời Binance) > STEEM (gần như đứng yên).
- Các cờ đỏ ảnh hưởng trực tiếp tới nhà đầu tư Việt Nam qua Binance: ARDR (đã hủy niêm yết), KSM (mất margin/futures, dấu hiệu Binance giảm ưu tiên), THETA (vụ kiện), FLOW (tiền lệ dừng mạng và suýt rollback).

### Gaps
- Không có số lượng dev theo từng chuỗi trong Electric Capital (developerreport.com không tải được trong ngân sách).
- Thiếu số liệu TVL/địa chỉ hoạt động cho INJ, KAVA, MINA, FLOW, CFX, KSM, AR (DeFiLlama và Artemis chưa được truy cập).
- Tin năm 2026 về KAVA, ROSE, AR chủ yếu từ trang tóm tắt AI của CoinMarketCap, độ tin cậy thấp. Chưa có tin năm 2026 về Conflux 3.0/AxCNH.
- Chưa có cập nhật về tiến trình vụ kiện của Theta năm 2026.
