# Coin chống lượng tử "lâu năm" KHÔNG có trên Binance spot: QRL, ABEL, CELL, QANX, MCM, XX (tính đến 2026-12-05)

Phương pháp và giới hạn (đọc trước):
- Ngày nghiên cứu: 2026-12-05. Môi trường bị chặn mạng: chỉ github.com tải trực tiếp được. coinmarketcap.com, theqrl.org, rootdata.com báo lỗi "host không được phép" khi WebFetch. Các con số giá, vốn hóa, khối lượng vì thế lấy từ **đoạn trích kết quả tìm kiếm** của các trang tổng hợp (CoinGecko, Bybit, CoinPaprika, Coinranking…), mỗi trang chụp vào một ngày khác nhau. Chúng **mâu thuẫn nhau** và không có số nào ngày 12/2026. Người viết báo cáo nên coi chúng là chỉ dấu về độ lớn (order of magnitude), không phải số hiện tại.
- Ngày commit GitHub lấy trực tiếp từ trang commits/releases trên github.com (không dùng API/gh CLI).
- Nhiều nguồn về ABEL, QANX, CELL là blog sàn (MEXC), bài tài trợ hoặc trang "AI summary" của CMC. Những chỗ đó được ghi rõ là nguồn yếu hoặc quảng bá.
- Kiểm tra niêm yết Binance: không tìm thấy thông báo Binance spot, Alpha hay Futures nào cho QRL, ABEL, CELL, QANX, MCM, XX ([tìm kiếm tổng hợp, có trang Binance Square chỉ là bài cộng đồng](https://www.binance.com/en/square/hashtag/abel)). Báo cáo trước của dự án này cũng ghi "không tìm thấy QRL được niêm yết trên Binance" (reports/Layer 1 Binance chống lượng tử.md). Đây là kết luận "không tìm thấy", chưa phải xác nhận phủ định từ Binance.

## 1. Mức sẵn sàng hậu lượng tử (thuật toán, phạm vi trên mainnet, kiểm toán, trạng thái)

### Takeaway
Chỉ **QRL 1.x** (XMSS từ 2018), **Abelian** (chữ ký vòng lattice từ 2022) và **Mochimo** (WOTS+ từ 2018) đang chạy mainnet mà mọi giao dịch đều ký bằng mật mã hậu lượng tử. **Cellframe** hỗ trợ Dilithium/Falcon/SPHINCS+ trên mạng đang chạy, nhưng chưa xác minh được là bắt buộc cho mọi chữ ký. Bản thân đội Cellframe vẫn nói "đang chuẩn bị full mainnet". **QANplatform** chưa có mainnet (TestNet), mã lõi đóng. **xx network** dùng WOTS+ cho ví "Sleeve" và kênh đồng thuận, nhưng repo chuỗi công khai ngừng cập nhật từ 06/2024. Bản nâng cấp QRL 2.0 (ML-DSA-87, tương thích EVM) vẫn ở testnet, đã kiểm toán khoảng 50%, chưa có ngày mainnet.

### Cited Findings
**QRL (Quantum Resistant Ledger)**
- QRL 1.x là chuỗi proof-of-work chạy mainnet từ 2018. Dữ liệu nghiên cứu thủ công của dự án này ghi "mọi giao dịch ký bằng XMSS (hàm băm) từ 2018" — [known_pq.json nội bộ; tóm tắt tìm kiếm QRL 2.0](https://www.theqrl.org/2/)
- QRL 2.0 (dự án "Zond"): Testnet V2 ra ngày 31/03/2026 và được đội ngũ gọi là "giai đoạn cuối của code freeze" — [QRL press](https://www.theqrl.org/press/qrl-launches-testnet-v2-for-its-postquantum-evmfriendly-blockchain/)
- Bản go-qrl v0.3.0 (02/04/2026) chuyển từ Dilithium 5 sang **ML-DSA-87** (chuẩn NIST FIPS 204, mức an ninh 5) và đổi tên go-zond thành go-qrl. Các bản v0.3.1 đến v0.3.3 (08/04/2026) sửa lỗi `qrl_sign` làm hỏng chữ ký ML-DSA-87 và sửa network/chain ID của Testnet V2. Trang releases chỉ nói đến testnet, không có bản mainnet — [GitHub go-qrl releases](https://github.com/theQRL/go-qrl/releases)
- Ngày 19/10/2026 có commit "feat(vm): add SHAKE256 at 0x06 and the 64-byte ML-DSA-87 frame at 0x03", tức máy ảo EVM của QRL 2.0 có precompile cho ML-DSA-87 — [GitHub go-qrl commits](https://github.com/theQRL/go-zond/commits/main)
- Kiểm toán: Halborn kiểm toán thư viện JS qrypto.js (@theqrl/mldsa87 v1.1.1, @theqrl/dilithium5). Kết quả là 13 phát hiện, tất cả ở mức Informational, QRL công bố ngày 03/04/2026 — [Halborn](https://www.halborn.com/audits/qrl-quantum-resistant-ledger/qrl-quantum-resistant-ledger-37d3f1); [QRL press](https://www.theqrl.org/press/halborn-audit-validates-qrls-postquantum-cryptography-library/)
- Trail of Bits kiểm toán go-qrllib, công bố 04/08/2026: 15 phát hiện, tất cả đã xử lý. Phạm vi là độ bền của API, không phải tính đúng của primitive mật mã — [QRL press](https://theqrl.org/press/qrl-announces-trail-of-bits-publication-of-security-assessment-of-its-cryptographic-heart-with-all-findings-resolved/)
- Weekly ngày 04/09/2026: tổng tiến độ kiểm toán đạt 50% (55% sau khi xử lý xong phần Ledger app), chưa nêu vấn đề nghiêm trọng nào. Mainnet 2.0 "phụ thuộc vào việc hoàn tất toàn bộ quy trình kiểm toán" và **chưa có ngày** — [QRL Weekly 2026-09-04](https://www.theqrl.org/weekly/2026-september-04/); [QRL 2.0 page](https://www.theqrl.org/2/); [blog QRL 2.0](https://www.theqrl.org/blog/qrl-2.0-building-the-bridge-to-the-next-era/)
- Bài báo của Google (arXiv:2603.28846, 30/03/2026) có một mục về các blockchain hậu lượng tử. Theo CriptoNoticias, Google coi QRL là mạng hậu lượng tử "vững chắc nhất kể từ khi ra đời". Tôi chưa đọc được nguyên văn bài báo — [arXiv](https://arxiv.org/abs/2603.28846); [CriptoNoticias](https://www.criptonoticias.com/tecnologia/criptomonedas-google-resistentes-a-la-cuantica/); [Google Research blog](https://research.google/blog/safeguarding-cryptocurrency-by-disclosing-quantum-vulnerabilities-responsibly/)

**Abelian (ABEL)**
- L1 proof-of-work, genesis 17/04/2022. Dùng chữ ký và bảo mật dựa trên lattice (các nguồn mô tả là "lấy cảm hứng từ CRYSTALS-Dilithium/Kyber"), kèm quyền riêng tư nhiều mức (hoàn toàn riêng tư, riêng tư có thể truy trách nhiệm, hoặc bút danh) — [Coinranking](https://coinranking.com/coin/fmg9u8e5s+abelian-abel/about); [LayerQu watchlist](https://layerqu.pages.dev/chains/abelian/)
- Giao dịch bí mật dùng chữ ký vòng lattice PQRingCT. Repo pqringctx mô tả mình là "A Post-Quantum Ring Confidential Transaction Scheme implementation written in Go", dựng từ PQRingCT v0.11.11 — [GitHub pqringctx](https://github.com/pqabelian/pqringctx)
- Kiểm toán: trang theo dõi LayerQu (ngày 02/06/2026) ghi "không tìm thấy kiểm toán bên thứ ba nào cho pqringct/pqringctx". Đây là nguồn thứ cấp, nên hiểu là "chưa tìm thấy" — [LayerQu](https://layerqu.pages.dev/chains/abelian/)
- Các tuyên bố quảng bá năm 2026: blog MEXC nói Abelian là một trong "ba dự án đã hoàn tất chuyển đổi PQC" theo bài báo của Google. Trang sự kiện do Abelian tổ chức nói ABEL được nhắc hai lần trong bài báo và đứng #1/72 trên chỉ số LayerQu. **Chưa xác minh được nguyên văn bài báo** — [MEXC blog](https://blog.mexc.com/mexc-creators/only-three-projects-made-google-quantum-list-abelian-abel-is-one-of-them/); [Luma PQBD 2026](https://luma.com/47tylonu)

**Cellframe (CELL)**
- Blog chính thức nói Falcon, CRYSTALS-Dilithium (lattice) và SPHINCS+ (hàm băm) "đã được tích hợp vào chuỗi". Ví khuyến nghị dùng ba loại chữ ký này. Các bài Telegram cũ hơn chỉ nhắc Picnic và Dilithium — [Cellframe blog](https://cellframe.net/blog/cellframe-alphabet-asymmetric-encryption/); [Telegram](https://t.me/s/cellframeworld/1354)
- Cellframe nghiên cứu chữ ký vòng hậu lượng tử ChipmunkRing (arXiv 10/2025), tách riêng khỏi bộ chữ ký trên mainnet — [arXiv 2510.09617](https://arxiv.org/html/2510.09617v1)
- Đánh giá của bên thứ ba qrindex: "không đủ bằng chứng để xác minh chữ ký PQ/lai là bắt buộc cho mọi giao dịch chi tiêu và mọi chữ ký đồng thuận trên mainnet", và chữ ký validator chưa được xác minh — [qrindex Cellframe](https://qrindex.pages.dev/projects/cellframe/)
- Trạng thái mainnet: cập nhật tháng 01/2026 của đội ngũ viết "final preparations are now underway for a full mainnet launch". Mạng đã chạy nhiều năm nhưng chưa được gọi là "full mainnet" — [Cellframe Worklog 01/2026](https://cellframe.net/blog/worklog-january-results-2026/); [CMC AI updates (nguồn yếu)](https://coinmarketcap.com/cmc-ai/cellframe/latest-updates/)
- CertiK Skynet xếp hạng "A" (15/01/2026). Đây là điểm xếp hạng, không phải kiểm toán mật mã — [Cellframe blog 01/2026](https://cellframe.net/blog/key-events-and-updates-in-the-cellframe-ecosystem-january-highlights-2026/)

**QANplatform (QANX)**
- Thuật toán: CRYSTALS-Dilithium. Giao thức XLINK gắn khóa ECDSA với **ML-DSA-65**. Hacken kiểm toán XLINK (công bố 20/11/2025, bài tài trợ/PR) và kiểm toán QVM (07/2025). Báo cáo QVM nêu pipeline build chạy ngoài môi trường xác định Hermit, có thể gây bất định — [The Quantum Insider](https://thequantuminsider.com/2025/11/20/qan-xlink-hacken-audit/); [Hacken QVM](https://hacken.io/audits/qanplatform/l1-qanplatform-qvm-feb2025/)
- **Mainnet công khai chưa ra mắt.** RootData (cập nhật 30/10/2026) ghi: theo cập nhật tháng 7 của đồng sáng lập, mạng vẫn ở TestNet v4 và mainnet còn chờ một "integration audit" chưa có ngày. CMC ghi lộ trình "mainnet 2026/2027". Tháng 8/2026 TestNet chuyển sang execution client của Ethereum, giữ QVM và XLINK — [RootData (qua tìm kiếm)](https://www.rootdata.com/projects/detail/QANX?k=OTMxNg%3D%3D); [CMC AI (nguồn yếu)](https://coinmarketcap.com/cmc-ai/qanplatform/latest-updates/); [qrindex QAN](https://qrindex.pages.dev/projects/qanplatform/)
- Mã nguồn L1 lõi nằm trên GitLab riêng (đóng), nên bên ngoài khó kiểm chứng tuyên bố kháng lượng tử. Tháng 5/2026 dự án công bố "rebase" kiến trúc lên bản triển khai chính thức của Ethereum — [qrindex QAN](https://qrindex.pages.dev/projects/qanplatform/)
- Token QANX hiện là token ERC-20/BEP-20 (hợp đồng Ethereum 0xaaa9…3aaa), dùng ECDSA, **không** chống lượng tử — [Phantom](https://phantom.com/tokens/ethereum/0xaaa9214f675316182eaa21c85f0ca99160cc3aaa)

**Mochimo (MCM)**
- Mainnet từ 25/06/2018, dùng chữ ký một lần dựa trên hàm băm WOTS+ — [CryptoSlate](https://cryptoslate.com/?p=132972); [CoinLore](https://www.coinlore.com/ro/out_web/34783)
- v3.0.0 "Production Release" (02/02/2026): định dạng sổ cái theo băm địa chỉ, tag tài khoản vĩnh viễn, giao dịch tới 256 đích, dễ thêm thuật toán chữ ký khác. Tiếp theo là v3.0.3 (06/03/2026) và v3.1.0-beta (18/04/2026). Bản beta gộp 21 bản sửa "F-series audit remediations" (tất định, data race, lỗ hổng có thể kích hoạt từ xa…). **Không nêu tên đơn vị kiểm toán** — [GitHub Mochimo releases](https://github.com/mochimodev/mochimo/releases)

**xx network (XX)**
- Do David Chaum dẫn dắt, xây trên Substrate. Đồng thuận xxBFT được whitepaper (2019, sửa 04/2021) mô tả là "quantum-secure", với giả định kênh giữa các node đã được thiết lập an toàn lượng tử — [whitepaper](https://xx.network/praxxis-technical-paper-v1.pdf); [chaum.com](https://www.chaum.com/)
- ChainSafe viết thư viện W-OTS+ bằng Rust và một pallet Substrate cho xx. Khóa validator là một cây Merkle các khóa một lần ("Placard", giống XMSS rút gọn). Ví "Sleeve" sinh khóa sẵn sàng cho lượng tử — [ChainSafe](https://blog.chainsafe.io/introducing-post-quantum-security-to-signatures-on-substrate/)
- xx messenger (ra 25/01/2022) dùng mật mã kháng lượng tử cho nội dung và cMix để xóa metadata — [Wikipedia](https://en.wikipedia.org/wiki/Xx_messenger); [BusinessWire](https://www.businesswire.com/news/home/20220125005773/en)

### Inferences
- Phân loại theo thang của known_pq.json: QRL = live (hash-based) và testnet (lattice ML-DSA cho 2.0). ABEL = live (lattice). MCM = live (hash-based). CELL = live một phần, mức bắt buộc chưa rõ (có cả lattice và hash, có linh hoạt thuật toán). QANX = testnet (lattice), token đang giao dịch vẫn là ERC-20 dùng ECDSA. XX = live một phần (WOTS+ cho đồng thuận/Sleeve). Theo hiểu biết của tôi, tài khoản Substrate thông thường dùng Sr25519, nhưng tôi **chưa tìm được nguồn** xác nhận giao dịch thường của xx dùng chữ ký nào.
- Riêng QANX có khoảng cách lớn giữa marketing ("blockchain kháng lượng tử") và thực tế (chưa có mainnet, mã đóng, token ERC-20).

### Gaps
- Chưa đọc được nguyên văn mục về blockchain hậu lượng tử trong arXiv:2603.28846 (host bị chặn), nên chưa xác minh được cách Google mô tả ABEL và QRL.
- Chưa tìm thấy báo cáo kiểm toán độc lập nào cho PQRingCT của Abelian, cho phần chữ ký của Cellframe, hay tên đơn vị kiểm toán Mochimo.
- Chưa biết tình trạng QRL 2.0 sau 09/2026, chẳng hạn kiểm toán đã quá 55% chưa (không tải được theqrl.org).
- Chưa xác minh được giao dịch thường trên xx chain có bắt buộc dùng WOTS+ hay không.

## 2. Nguồn cung (hard cap, % lưu hành, lạm phát, mở khóa, vốn hóa so với FDV)

### Takeaway
Cả 6 coin đều có trần cung tối đa công bố, nhưng nhiều con số giữa các nguồn mâu thuẫn nhau. QRL có trần 105 triệu, phát hành theo đường cong suy giảm khoảng 200 năm. ABEL có trần khoảng 225,18 triệu, lưu hành khoảng 53–61%. QANX có trần khoảng 3,33 tỷ, lưu hành khoảng 51–63%. CELL không có trần ổn định: cung khoảng 30–37,7 triệu tùy nguồn, phát thêm 2 triệu CELL năm 2026 theo bỏ phiếu. MCM có trần 76,49 triệu (wiki) nhưng CMC ghi tổng cung 79,5 triệu. XX có trần khoảng 1 tỷ, lưu hành khoảng 36%.

### Cited Findings
- **QRL:** trần 105 triệu, khoảng 40 triệu phát hành dần qua đào theo đường cong suy giảm mũ trong khoảng 200 năm. Ảnh chụp trên trang chính thức: tổng cung 79.696.027, lưu hành 70.781.305 (khoảng 67% trần). Dự trữ của Foundation cộng số dư chưa migrate dưới 1% tổng cung — [QRL tokenomics](https://www.theqrl.org/tokenomics). KuCoin ghi lưu hành 70.941.734 vào 05/04/2026 — [KuCoin](https://www.kucoin.com/price/QRL). Một đoạn CoinGecko ghi "110 triệu", mâu thuẫn — [CoinGecko](https://www.coingecko.com/en/coins/quantum-resistant-ledger)
- **ABEL:** trần 225,18 triệu. Lưu hành: 119,93 triệu (CMC) so với 136.359.181 (CoinGecko). Tổng cung khoảng 136–141 triệu — [CMC](https://coinmarketcap.com/currencies/abelian/); [CoinGecko](https://www.coingecko.com/en/coins/abelian)
- **CELL:** trang chính thức ghi tổng cung khoảng 37,735 triệu và lưu hành khoảng 37,17 triệu. CMC ghi tổng 37,73 triệu, lưu hành 28,59 triệu. Coinranking ghi 30,30 triệu — [cellframe.net](https://cellframe.net/); [CMC](https://coinmarketcap.com/currencies/cellframe); [Coinranking](https://coinranking.com/coin/-rnE1QO52+cellframe-cell/about). Cộng đồng bỏ phiếu phát hành 2 triệu CELL (CF-20) làm thưởng validator cho năm 2026, tương đương khoảng 5–7% cung — [Cellframe blog](https://cellframe.net/blog/results-of-the-vote-on-determining-the-reward-token-emission-amount-for-2026/). Halving thưởng validator 50% vào 09/2025 theo nguồn thứ cấp — [OurCryptoTalk](https://ourcryptotalk.com/news/cellframe-halving-announced-to-tackle-token-inflation). Đội ngũ nói phí mạng "có thể đốt" — [AMA](https://cellframe.net/blog/ama-april-4-news-major-changes-and-preparations-for-the-mainnet-launch/)
- **QANX:** trần khoảng 3,33 tỷ. Lưu hành 1,70 tỷ (Bybit, 22/07/2026), 1,81 tỷ với tổng 2,2 tỷ (CMC), 2,1 tỷ (Phantom, 27/06/2026) — [Bybit](https://www.bybit.com/en/price/qanplatform/); [CMC](https://coinmarketcap.com/currencies/qanplatform); [Phantom](https://phantom.com/tokens/ethereum/0xaaa9214f675316182eaa21c85f0ca99160cc3aaa)
- **MCM:** wiki cộng đồng ghi trần 76.493.180. CMC ghi tổng cung 79.533.882 và để trống trần. Lưu hành 15,7 triệu hoặc 28 triệu tùy trang CMC. Có khoảng 4,7 triệu MCM "instamine" — [GitHub wiki](https://www.github.com/mochimodev/mochimo/wiki); [CMC](https://coinmarketcap.com/currencies/mochimo/tools/); [CoinLore](https://www.coinlore.com/ro/out_web/34783)
- **XX:** lưu hành khoảng 357,75 triệu trên trần 999.882.351 (khoảng 36%) — [KuCoin](https://www.kucoin.com/en-au/price/XX)

### Inferences
- FDV/vốn hóa ước tính (chỉ để tham khảo, dựa vào các số trên): QRL khoảng 1,5 lần (105/70,8), ABEL khoảng 1,6–1,9 lần, QANX khoảng 1,6–2 lần, XX khoảng 2,8 lần, MCM có thể từ 2,7 đến 5 lần nếu số lưu hành 15,7–28 triệu là đúng. Với XX và MCM, áp lực pha loãng tiềm năng lớn nhất. Với QRL, phần còn lại phát hành rất chậm qua đào.
- CELL không phải "nguồn cung cố định như Bitcoin": phát thải do bỏ phiếu hằng năm, và các nguồn lệch nhau tới khoảng 25%.

### Gaps
- Không có lịch mở khóa (unlock) chi tiết cho QANX và ABEL từ nguồn chính thức. Phần không lưu hành của QANX (khoảng 1,5 tỷ) thuộc ai và mở khi nào thì chưa rõ.
- Chưa xác nhận được trần cung chính xác của MCM (76,49 triệu theo wiki, khác với tổng 79,5 triệu của CMC).

## 3. Còn hoạt động và được đánh giá thế nào (GitHub, phát hành 2025–2026, đội ngũ, cảm nhận cộng đồng, cờ đỏ)

### Takeaway
Hoạt động phát triển mạnh nhất là **Cellframe** (commit ngày 04/12/2026) và **QRL** (QRL 1.x ngày 18/11/2026, go-qrl ngày 20/10/2026). **Abelian** còn hoạt động (pqabelian/abec ngày 12/10/2026, repo phụ 27/11/2026). **Mochimo** commit gần nhất 18/04/2026, đã quá 90 ngày nên **trượt** tiêu chí 90 ngày của công cụ. **QANplatform** chỉ có repo SDK/docs công khai (docs 17/04/2026), mã lõi đóng. **xx network**: repo chuỗi trên GitHub dừng ở 28/06/2024, gần như không có tin tức 2026. Cờ đỏ lịch sử: QANX bị hack bridge 2 lần năm 2022, CELL bị khai thác flash loan năm 2023.

### Cited Findings
**Commit GitHub (kiểm tra trực tiếp ngày 05/12/2026)**
- QRL 1.x `theQRL/QRL` master: commit gần nhất 18/11/2026 ("Merge pull request #1824 from theQRL/dev", sửa lỗi mining/quarantine ngày 17/11) — [GitHub](https://github.com/theQRL/QRL/commits/master)
- QRL 2.0 `theQRL/go-qrl` main: 20/10/2026 — [GitHub](https://github.com/theQRL/go-zond/commits/main)
- Abelian `pqabelian/abec` main: 12/10/2026 (thêm chính sách công bố lỗ hổng). Các repo khác của org: abelian-lib-abelethash 27/11/2026, pqringct/pqringctx 21/10/2026. Org `abesuite` cũ không còn hoạt động — [GitHub abec](https://github.com/pqabelian/abec/commits/main); [GitHub pqabelian](https://github.com/pqabelian)
- Cellframe `demlabs-cellframe/cellframe-node` master: 04/12/2026. cellframe-sdk và dap-sdk cũng cập nhật 04/12/2026 — [GitHub commits](https://github.com/demlabs-cellframe/cellframe-node/commits/master); [GitHub org](https://github.com/demlabs-cellframe)
- QANplatform org (18 repo): mới nhất là docs 17/04/2026, các SDK khác 10–12/2024. Không có repo node/L1 công khai — [GitHub](https://github.com/QANplatform)
- Mochimo `mochimodev/mochimo` master: 18/04/2026 (v3.1.0-beta) — [GitHub](https://github.com/mochimodev/mochimo/commits/master)
- xx network `xx-labs/xxchain` master: 28/06/2024 ("Enable bridge"). Org xx-labs trên GitHub chỉ còn hiện repo exchange-integration (26/03/2024) — [GitHub xxchain](https://github.com/xx-labs/xxchain/commits/master); [GitHub xx-labs](https://github.com/xx-labs). Lưu ý: mã chính của xx có thể nằm ở máy chủ git riêng mà tôi không kiểm tra được.

**Phát hành, đội ngũ, cảm nhận**
- QRL: dự án ra Testnet V2 (03/2026), có kiểm toán Halborn (04/2026) và Trail of Bits (08/2026), ra weekly đều đặn ít nhất đến 09/2026 — [QRL Weekly](https://www.theqrl.org/weekly/2026-september-04/)
- Đầu 04/2026, cú sốc từ bài báo Google kéo nhóm coin lượng tử tăng: CELL tăng khoảng 40% trong 24 giờ ngày 01/04/2026 cùng QRL và ABEL (CMC AI trích CoinDesk, chưa kiểm chứng). Bài MEXC ghi QRL và CELL tăng khoảng 50% — [CMC AI](https://coinmarketcap.com/cmc-ai/cellframe/latest-updates/); [MEXC news](https://www.mexc.com/news/996730)
- Cellframe: ví 4.5.9 khôi phục DEX (26/01/2026) và đại tu DEX gốc (02/2026). Có AMA định kỳ với Dmitry Gerasimov (08/2025, 12/2025) — [Cellframe blog](https://cellframe.net/blog/key-events-and-updates-in-the-cellframe-ecosystem-january-highlights-2026/); [AMA 12/2025](https://cellframe.net/blog/ama-transcript-with-dmitry-gerasimov-december-25-2025/)
- Mochimo: ra v3.0.0 (02/2026) và niêm yết Biconomy (03/12/2025). Giá rơi mạnh trong 2026: khoảng $0,267 (10/02/2026), khoảng $0,04 (26/11/2026, giảm 39% trong 1 ngày theo Bitget). Các nguồn mâu thuẫn về đỉnh giá (Bitget ghi ATH $0,8693, BTC-Echo ghi ATH $0,155 ngày 23/10/2026) — [Coingabbar](https://www.coingabbar.com/en/crypto-listings/mochimo-token-listing-on-biconomy-exchange); [Coinranking](https://coinranking.com/coin/4-eVmYSUyxb+mochimo-mcm); [Bitget](https://www.bitget.com/ja/price/mochimo); [BTC-Echo](https://www.btc-echo.de/kurs/mochimo/)
- xx network: chaum.com vẫn ghi Chaum "đang dẫn dắt xx network". Không tìm thấy tin tức dự án nào trong 2026, và Stocktwits báo không có tin — [chaum.com](https://www.chaum.com/); [Stocktwits](https://stocktwits.com/coins/xxcoin)

**Cờ đỏ**
- QANX: ngày 11/10/2022 ví deployer của QANX Bridge bị chiếm do lỗ hổng tạo địa chỉ vanity Profanity. Thiệt hại 1,16–2 triệu USD tùy nguồn, giá token rơi khoảng 94%. Trước đó, 05/2022, bridge bị rút 100,45 triệu QANX do lỗi kiểm tra tham số trong module ký — [The Block](https://www.theblock.co/post/176118/hacker-drains-1-million-from-qanplatform-bridge-token-slumps-94); [Decrypt](https://decrypt.co/111633/quantum-resistant-blockchain-qanplatform-suffers-bridge-hack-1-million); [QAN Medium](https://medium.com/qanplatform/qanx-bridge-disclosure-analysis-continuously-updated-849f7a91d05e)
- QANX: mainnet bị trì hoãn nhiều năm, vẫn ở TestNet và chờ kiểm toán tích hợp tính đến 10/2026; mã lõi đóng — [qrindex](https://qrindex.pages.dev/projects/qanplatform/)
- CELL: ngày 01/06/2023 bị tấn công flash loan vào hợp đồng LpMigration trên BSC. Thiệt hại khoảng 76.112 USD, giá CELL giảm 41,2% — [SlowMist](https://slowmist.medium.com/a-brief-analysis-on-the-cellframe-hack-b74b72b8e2e6); [SolidityScan](https://blog.solidityscan.com/?p=101)
- CELL: "full mainnet" vẫn chưa hoàn tất sau nhiều năm. Mục roadmap không ghi ngày — [Cellframe roadmap](https://cellframe.net/roadmap)

### Inferences
- Theo tiêu chí 3 của công cụ (có push GitHub trong 90 ngày, tức sau khoảng 06/09/2026): QRL, CELL, ABEL **đạt**. MCM (04/2026) và XX (06/2024) **trượt**. QANX trượt nếu chỉ xét repo công khai (04/2026).
- QRL có nhiều tín hiệu "dự án nghiêm túc" nhất: hai kiểm toán mật mã độc lập có tiếng và một lộ trình dựa trên kiểm toán. Rủi ro chính là lịch mainnet 2.0 chưa xác định.
- xx network có dấu hiệu suy giảm (repo dừng từ 2024, không có tin 2026), dù người sáng lập nổi tiếng.

### Gaps
- Không đo được tín hiệu sử dụng on-chain (số giao dịch, địa chỉ hoạt động, hashrate) cho bất kỳ coin nào vì explorer và CMC không truy cập được.
- Không tìm thấy phân tích độc lập 2025–2026 có uy tín (Messari, Kaiko…) về các coin này. Phần lớn nội dung là blog sàn hoặc bài tài trợ.
- Không kiểm tra được git.xx.network hay GitLab của QAN.

## 4. Khả năng giao dịch và thanh khoản (sàn, vốn hóa, khối lượng 24h, trạng thái Binance)

### Takeaway
Cả 6 coin đều thanh khoản rất mỏng, giao dịch chủ yếu trên MEXC, Gate, BitMart, BingX, XT, LBank. Khối lượng 24h điển hình chỉ vài chục đến vài trăm nghìn USD. QRL lớn nhất (vốn hóa khoảng 68–130 triệu USD tùy ngày) nhưng khối lượng có lúc chỉ khoảng 63–72 nghìn USD/ngày. Không coin nào có trên Binance (spot, Alpha hay Futures) theo những gì tôi tìm được. KuCoin xác nhận chưa niêm yết QRL. Thanh khoản thấp là rủi ro lớn nhất cho nhà đầu tư nhỏ lẻ: trượt giá cao, khó thoát vị thế.

### Cited Findings
- **QRL:** CoinPaprika 03/11/2026: giá $1,1634, vốn hóa $79,04 triệu, hạng #274. Bybit 22/07/2026: $0,87, vốn hóa $68,11 triệu. Blockworks (không ghi ngày): $1,66, vốn hóa $130,13 triệu. CoinGecko (không ghi ngày): vốn hóa $95,6 triệu, khối lượng 24h khoảng $72K, trong đó cặp QRL/USDT trên MEXC khoảng $63,6K — [CoinPaprika](https://coinpaprika.com/coin/qrl-quantum-resistant-ledger); [Bybit](https://www.bybit.com/en/price/quantum-resistant-ledger/); [Blockworks](https://blockworks.co/price/qrl); [CoinGecko](https://www.coingecko.com/en/coins/quantum-resistant-ledger). Sàn: MEXC (chính), XT.COM, BitMart, Tapbit, LBank (niêm yết 01/03/2024), Dex-Trade. Không có cặp fiat. KuCoin ghi "chưa niêm yết chính thức" — [Coinranking](https://coinranking.com/coin/2BggBOVjpi2jr+quantumresistantledger-qrl); [CoinCodex](https://coincodex.com/crypto/quantum-resistant-ledger/exchanges); [LBank](https://www.newsfilecorp.com/release/199867/LBank-Exchange-Will-List-The-Quantum-Resistant-Ledger-QRL-on-March-1-2024); [KuCoin](https://www.kucoin.com/price/QRL). Trang chính thức theqrl.org/markets còn liệt kê kênh OTC (DV Chain) — [QRL markets](https://www.theqrl.org/markets)
- **ABEL:** vốn hóa khoảng $6,6–12,4 triệu (Blockworks $6,62 triệu, CryptoSlate $9,08 triệu, CMC $8,17 triệu; Stocktwits khoảng $9,52 triệu với giá $0,0677 đầu 08/2026). Khối lượng 24h $13K (CMC) đến $31K (CoinGecko). Giao dịch trên 2 sàn, MEXC chiếm phần lớn — [CoinGecko](https://www.coingecko.com/en/coins/abelian); [CMC](https://coinmarketcap.com/currencies/abelian/); [Blockworks](https://blockworks.co/price/abel); [Stocktwits](https://stocktwits.com/coins/abelian)
- **CELL:** Bybit 17/10/2026: giá khoảng $0,0685, vốn hóa khoảng $2,55 triệu, khối lượng 24h khoảng $152K. CoinGecko (không ghi ngày): vốn hóa $2,47 triệu, khối lượng $34,5K. CoinLore (09/2026): vốn hóa $944K. Có trên khoảng 6 sàn (MEXC, Gate, BingX, BitMart). Chưa xác nhận có trên KuCoin — [Bybit](https://www.bybit.com/en/price/cellframe/); [CoinGecko](https://www.coingecko.com/coins/cellframe); [CoinLore](https://www.coinlore.com/coin/cellframe/exchanges); [Coinranking](https://coinranking.com/coin/-rnE1QO52+cellframe-cell)
- **QANX:** Bybit 22/07/2026: giá khoảng $0,0131, vốn hóa khoảng $22,34 triệu, khối lượng khoảng $213K. Trust Wallet 12/10/2026: vốn hóa $41,4 triệu, khối lượng $56,7K (giá và vốn hóa không khớp nhau). Sàn: Gate (sàn CEX đầu tiên), BingX, BitMart, cùng DEX (Uniswap/PancakeSwap, vì là ERC-20/BEP-20) — [Bybit](https://www.bybit.com/en/price/qanplatform/); [Trust Wallet](https://trustwallet.com/price/qanplatform); [Coinranking](https://coinranking.com/coin/q6_Duzju8+qanplatform-qanx); [Investing.com](https://investing.com/news/cryptocurrency-news/qanplatform-qanx-the-quantumresistant-blockchain-platform-launches-its-cex-listing-journey-on-gateio-2692562); [QAN Medium BingX](https://medium.com/qanplatform/qanx-token-listing-on-bingx-7e11fa59ce0c)
- **MCM:** vốn hóa khoảng $1,48 triệu (Stocktwits, 20/11/2026), giá khoảng $0,04 (Bitget, 26/11/2026). Sàn: Biconomy (từ 03/12/2025). Coinranking (02/2026) báo "không có dữ liệu sàn" — [Stocktwits](https://stocktwits.com/coins/mochimo); [Bitget](https://www.bitget.com/ja/price/mochimo); [Coingabbar](https://www.coingabbar.com/en/crypto-listings/mochimo-token-listing-on-biconomy-exchange)
- **XX:** giá khoảng $0,0047 (CryptoSlate, 09/10/2026), khoảng $0,0052 (Bybit, 26/07/2026). Đáy 2026 mâu thuẫn: $0,00213 (Bybit, 05/05/2026) so với $0,001342 (CryptoSlate, 17/09/2026). Vốn hóa ước tính khoảng $1,7 triệu (357,75 triệu XX × $0,0047, tự tính). Sàn: MEXC (XX/USDT), có trang KuCoin. CoinCodex ghi chỉ có "1 sàn" — [CryptoSlate](https://cryptoslate.com/coins/xx-network/); [Bybit](https://www.bybit.com/en/price/xxcoin/); [MEXC](https://www.mexc.com/exchange/XX_USDT); [CoinCodex](https://coincodex.com/crypto/elixxir/exchanges)
- **Binance:** không tìm thấy thông báo niêm yết spot, Alpha hay Futures cho cả 6 coin. Các trang Binance Square chỉ là bài của cộng đồng — [Binance Square #ABEL](https://www.binance.com/en/square/hashtag/abel); [Binance Square #QRL](https://www.binance.com/ar/square/hashtag/qrl)

### Inferences
- Xếp theo vốn hóa ước tính cuối 2026: QRL (khoảng $80 triệu) > QANX (khoảng $20–40 triệu) > ABEL (khoảng $7–10 triệu) > CELL (khoảng $1–2,5 triệu) ≈ XX (khoảng $1,7 triệu) ≈ MCM (khoảng $1,5 triệu). Ba coin cuối thuộc nhóm micro-cap, có thể bị hủy niêm yết hoặc thao túng giá.
- Khối lượng/vốn hóa của QRL chỉ khoảng 0,1%/ngày, nghĩa là một lệnh vài chục nghìn USD đã có thể làm xê dịch giá. Với người Việt, phải mua qua MEXC/Gate (không có Binance, không có fiat) nên còn thêm rủi ro sàn.
- Nhóm coin này biến động theo tin tức lượng tử (sóng 04/2026 sau bài báo Google), không chỉ theo tiến độ dự án.

### Gaps
- Không có số liệu vốn hóa và khối lượng thống nhất nào tại ngày 05/12/2026 (CMC và CoinGecko bị chặn). Cần chạy lại bằng API khi có mạng.
- Chưa xác nhận được danh sách sàn đầy đủ, hiện tại của ABEL, MCM, XX. Chưa xác nhận Bybit/OKX có niêm yết spot coin nào trong nhóm hay không: các trang "price" của Bybit không đồng nghĩa với có cặp giao dịch.
