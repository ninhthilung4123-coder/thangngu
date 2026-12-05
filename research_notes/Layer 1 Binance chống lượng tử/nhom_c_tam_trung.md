# Nhóm C (tầm trung): ATOM, FIL, ETC, VET, EGLD, XTZ, NEO, QTUM, ONT, ZIL, ONE, ICX, IOST, đánh giá theo 3 tiêu chí (tính đến 2026-12-05)

Ghi chú phương pháp (đọc trước):
- Ngày hoạt động GitHub lấy bằng cách mở trang commits trên github.com (WebFetch) ngày 2026-12-05. Tezos lấy từ feed Atom của GitLab (kho chính của Tezos nằm trên GitLab). Mốc 90 ngày là khoảng **2026-09-06**.
- Trong phiên này không vào được một số trang (DNS bị chặn): cryptotimes.io, spotlight.tezos.com, aicoin.com, docs.cosmos.network, crypto.news. Thông tin từ các trang đó chỉ lấy qua đoạn trích của công cụ tìm kiếm, nên được đánh dấu "(theo trích dẫn tìm kiếm)".
- Rất nhiều số liệu nguồn cung đến từ trang tổng hợp (CMC, MEXC, altFINS, KuCoin blog). Các số này lệch nhau giữa các nguồn, nên chỉ coi là gần đúng.
- `known_pq.json` hiện chưa có coin nào trong nhóm này.

## Câu hỏi 1: Mức chuẩn bị hậu lượng tử của từng coin (trạng thái, thuật toán, ngày, nguồn)

### Takeaway
Trong 13 coin, chỉ **Tezos** (ML-DSA-44 trên testnet, tắt bằng cờ trên mainnet, và Quantumnet dùng XMSS) và **Cosmos** (ML-DSA-65 đã có trong phần mềm Cosmos SDK v0.55/CometBFT v0.40, nhưng Cosmos Hub chưa kích hoạt) có sản phẩm cụ thể. MultiversX mới chỉ có thông báo chung chung ngày 29/10/2026 về "nền móng". NEO chỉ có nghiên cứu cũ từ 2018. 9 coin còn lại không tìm thấy kế hoạch nào: FIL, ETC, VET, QTUM, ONT, ZIL, ONE, ICX, IOST.

### Cited Findings
**XTZ (Tezos): testnet. ML-DSA-44 (lattice) và XMSS (hàm băm)**
- Bản nâng cấp Ushuaia lên mainnet ngày 30/6/2026 tại block 13,857,889. Đây là lần nâng cấp giao thức thứ 21 — [Tezos Spotlight "Ushuaia is live"](https://spotlight.tezos.com/ushuaia-is-live/) (theo trích dẫn tìm kiếm); [tezos.com media](https://tezos.com/media-center/2026/ushuaia-is-live/)
- Loại tài khoản tz5 (ML-DSA-44, FIPS 204) nằm sau cờ `tz5_account_enable`, **mặc định TẮT trên mainnet**. Ngay cả trên testnet, tz5 cũng không làm được delegate hay consensus key — [Octez docs, Protocol Ushuaia](https://octez.tezos.com/docs/protocols/025_ushuaia.html)
- Muốn bật tz5 trên mainnet cần một đề xuất giao thức mới và một vòng bỏ phiếu quản trị. Khóa công khai ML-DSA-44 khoảng 1,3 KB, chữ ký khoảng 2,4 KB (Ed25519 là 32/64 byte) — [ourcryptotalk](https://ourcryptotalk.com/news/tezos-post-quantum-accounts-tz5) (nguồn thứ cấp; nguồn này viết như thể tz5 đã "ra mắt", điều đó gây hiểu lầm)
- Quantumnet là testnet thử nghiệm, ra mắt tháng 9/2026. Chữ ký xác nhận đồng thuận chuyển từ BLS sang **XMSS (hàm băm)**, gộp bằng STARK; ZODA thay cho cam kết KZG. Nhóm phát triển nói đây là thí nghiệm, chưa có mốc thời gian lên mainnet — [The Quantum Insider, 24/9/2026](https://thequantuminsider.com/2026/09/24/tezos-launches-quantumnet-post-quantum-testnet/); [Forklog](https://forklog.com/en/news/tezos-launches-quantumnet-post-quantum-testnet)

**ATOM (Cosmos Hub): phần mềm đã phát hành, Hub chưa kích hoạt. ML-DSA-65 (lattice)**
- Gói "Ledger Security 2026.1" gồm Cosmos SDK v0.55.0 và CometBFT v0.40.0, hỗ trợ ML-DSA-65 cho cả khóa đồng thuận lẫn khóa tài khoản người dùng, kèm remote signer `cosmos-kms`. Báo chí đưa tin khoảng 8/10/2026 — [Crypto Times, 8/10/2026](https://cryptotimes.io/2026/10/08/cosmos-moves-to-post-quantum-cryptography-with-new-ledger-update) (theo trích dẫn tìm kiếm); [Crypto-Economy](https://crypto-economy.com/cosmos-prepares-for-the-quantum-era-with-new-post-quantum-ledger-upgrade/)
- Validator chuyển sang khóa mới bằng **xoay khóa (key rotation)**. Đồng thuận chỉ được coi là an toàn hậu lượng tử khi các validator nắm ≥2/3 quyền biểu quyết đã xoay sang ML-DSA. Chuỗi phải thêm `ml_dsa_65` vào `validator.pub_key_types`. Mọi chuỗi đối tác qua IBC phải lên CometBFT ≥v0.40 trước, nếu không light client cũ sẽ hỏng. Tài khoản người dùng trên chuỗi EVM vẫn phải dùng eth_secp256k1 — [Cosmos docs: post-quantum keys](https://docs.cosmos.network/sdk/latest/keys/post-quantum-keys); [Cosmos docs: migrate validator ML-DSA](https://docs.cosmos.network/sdk/latest/keys/migrate-validator-ml-dsa) (theo trích dẫn tìm kiếm)
- Có mâu thuẫn về phiên bản: báo chí ghi cosmos-kms v0.1.0, còn trang phát hành chính thức ghi v1.0.0 — [Cosmos docs release](https://docs.cosmos.network/sdk/latest/upgrade/release) (theo trích dẫn tìm kiếm)
- Kho Gaia (phần mềm của Cosmos Hub): ngày 24/11/2026 có commit "bump CometBFT to v0.38.26", ngày 25/11/2026 có commit "test: extend ML-DSA-65 light client integration tests (#4255)" — [github.com/cosmos/gaia/commits/main](https://github.com/cosmos/gaia/commits/main)

**EGLD (MultiversX): roadmap/thông báo, chưa xác minh được chi tiết**
- Ngày 29/10/2026, đồng sáng lập Beniamin Mincu công bố MultiversX "đặt nền móng mật mã để tài khoản có thể chuyển sang bảo mật hậu lượng tử". Ông dẫn phát hiện tháng 3 của Google Quantum AI rằng tài nguyên cần để phá ECC 256-bit đã giảm khoảng 20 lần. Thông báo không nêu tên thuật toán, lộ trình hay mạng nào (mainnet/testnet) — [AICoin news flash](https://www.aicoin.com/en/news-flash/3157506) (theo trích dẫn tìm kiếm; không mở được trang)
- Không tìm thấy tài liệu kỹ thuật hay MIP chính thức về cơ chế chuyển đổi — [tìm kiếm kênh MultiversXAnn](https://t.me/s/MultiversXAnn/2638) (không có chi tiết)

**NEO: chỉ có nghiên cứu (cũ, năm 2018)**
- Tháng 10/2018, NGD hợp tác nghiên cứu với Arqit. Dự án NeoQS định làm cơ chế mật mã dựa trên lattice (bài toán SVP/CVP) — [Neo News Today](https://neonewstoday.com/general/ngd-and-arqit-announce-research-partnership-focused-on-quantum-resistance/); [NEO Council Medium](https://medium.com/@NEO_Council/ngd-announces-research-partnership-with-arqit-6036f94cc5d9)
- Neo yellow paper chỉ ghi NeoQS là "dự kiến" (envisioned) — [NeoResearch yellow paper, Cryptography](https://github-redirect.dependabot.com/NeoResearch/neo2-yellowpaper/blob/master/sections/04_Cryptography.md)
- Không tìm thấy bản phát hành NeoQS nào, cũng không có kế hoạch hậu lượng tử 2025–2026 cho Neo N3. Hard fork kế tiếp được nhắc tới là "Gorgon" (phí theo opcode), không liên quan lượng tử — [altFINS NEO](https://altfins.com/crypto-screener/neo-neo)
- Lưu ý dễ nhầm: bài báo "Neo: Lattice-based folding scheme" (Nguyen & Setty, 2025) **không liên quan** đến blockchain NEO — [IACR news](https://iacr.org/news/item/25072)

**FIL (Filecoin): không tìm thấy**
- Một trang theo dõi bên thứ ba (ngày 1/5/2026) cho biết không có FIP, bài blog của Foundation hay nghiên cứu nào của Protocol Labs về việc chuyển sang hậu lượng tử. Filecoin dùng BLS12-381 (cho block và drand) và secp256k1 (địa chỉ f1) — [layerqu tracker](https://layerqu.pages.dev/chains/filecoin/) (nguồn mang tính vận động, không chính thức)

**VET (VeChain): không tìm thấy**
- Không có VIP hay bài blog chính thức nào về chữ ký hậu lượng tử. Một bài viết chất lượng thấp gọi Hayabusa là có "quantum resistant features" nhưng không nêu thuật toán. Interstellar (VIP-255) chỉ thêm precompile BLS12-381, mà đó là đường cong elliptic, không phải hậu lượng tử — [Bitrue blog VIP-255](https://www.bitrue.com/blog/vechain-interstellar-upgrade); [ourcryptotalk Hayabusa](https://ourcryptotalk.com/news/vechain-hayabusa-upgrade-dpos-nft-tokenomics)

**ETC, QTUM, ONT, ZIL, ONE, ICX, IOST: không tìm thấy**
- ETC: tìm "Ethereum Classic quantum ECIP" chỉ ra kết quả về ETH, không có ECIP nào về lượng tử — [kết quả về ETH, The Block](https://theblock.co/news/ecosystems/2026-09-08-ethereum-foundation-quantum-resistance-2029-413716)
- QTUM, ONT: tìm kiếm không ra kết quả nào nói riêng về dự án (xem Gaps)
- ZIL: tin tức 2026 xoay quanh việc chuyển đổi và sự cố bảo mật, không có gì về lượng tử — [crypto.news Zilliqa](https://crypto.news/binance-backs-zilliqa-evm-migration-as-legacy-zil-network-is-retired/) (theo trích dẫn tìm kiếm)

### Inferences
- Cosmos Hub (ATOM) **chưa** chạy ML-DSA trên mainnet. Gaia vẫn dùng CometBFT v0.38.x (commit ngày 24/11/2026), trong khi ML-DSA cần v0.40. Commit test light client ML-DSA-65 cho thấy Hub đang chuẩn bị để xác minh được các chuỗi đối tác dùng ML-DSA. Nên xếp loại "roadmap (phần mềm đã sẵn, Hub chưa nâng cấp)". Điểm cộng lớn về linh hoạt mã hóa: xoay khóa không cần đổi danh tính validator.
- Tezos là dự án tiến xa nhất trong nhóm. Họ có cả lattice (ML-DSA-44) lẫn hàm băm (XMSS ở Quantumnet), và có tiền lệ nhiều loại đường cong cùng tồn tại. Theo kiến thức nền, Tezos có tz1 Ed25519, tz2 secp256k1, tz3 P-256, tz4 BLS (không lấy nguồn trong phiên này). Cơ chế tự sửa đổi giao thức (on-chain amendment) cho phép đổi chữ ký mà không cần hard fork. Trạng thái nên ghi là **testnet**, không phải live.
- MultiversX chỉ nên ghi là "roadmap (chưa xác minh)" cho tới khi có tài liệu kỹ thuật. Không nên tính là đã triển khai.
- Gợi ý trong đề bài về "VeChain có thông báo hậu lượng tử 2025–2026" **không được xác nhận**.

### Gaps
- Không mở được tài liệu Cosmos và trang Tezos Spotlight do DNS bị chặn trong phiên. Chi tiết được lấy từ đoạn trích của công cụ tìm kiếm.
- MultiversX: không tìm được tên thuật toán, testnet/mainnet hay ngày triển khai. Cần xem blog multiversx.com hoặc kho mx-specs.
- Không có nguồn chuyên biệt nào về lượng tử cho QTUM, ONT, IOST, ONE, ICX. "Không tìm thấy" nghĩa là tìm kiếm không ra kết quả, chưa phải đã kiểm tra hết kho mã.
- Commit Ontology ngày 27/11/2026 "update fork height and crypto" chưa được kiểm tra nội dung (có thể chỉ là nâng cấp thư viện mật mã).

## Câu hỏi 2: Giới hạn nguồn cung, tỷ lệ lưu hành, cơ chế lạm phát/giảm phát, thay đổi chính sách

### Takeaway
Các coin có trần cứng rõ ràng và lưu hành đã gần hết trần: QTUM (~98%), ZIL (~96%), ETC (~75%), NEO (~70%), VET (trần 86,7 tỷ). FIL có trần 2 tỷ trong tài liệu nhưng không được ép trong mã (CoinGecko ghi ∞). **EGLD đã bỏ trần 31,4 triệu** (đề xuất Economic Evolution, 2025). ATOM và XTZ không có trần và đang lạm phát. IOST có trần 90 tỷ, nhưng nguồn cung từng bị nhân đôi và lạm phát khoảng 7%.

### Cited Findings
- **QTUM:** trần 107,822,406. Lưu hành khoảng 106,07 triệu (~98%). Phần thưởng PoS giảm một nửa khoảng 4 năm một lần; lần giảm tháng 11/2025 còn 0,25 QTUM/block, lạm phát ~0,23–0,25%/năm, lần giảm kế tiếp khoảng 9/2027. Con số "1%/năm" là dữ liệu cũ — [qtum.info](https://qtum.info/); [CoinMarketCap QTUM](https://coinmarketcap.com/currencies/qtum/); [altFINS](https://altfins.com/crypto-screener/qtum-qtum)
- **ZIL:** trần 21 tỷ. Lưu hành khoảng 20,09 tỷ (CMC), Coinbase ghi 19,53 tỷ, tức khoảng 93–96%. Tokenomics của Zilliqa 2.0 nhắm lạm phát ròng bằng 0 (thưởng staking cân bằng với phí bị đốt) để không cạn phần còn lại dưới trần — [roadmap.zilliqa.com tokenomics](https://roadmap.zilliqa.com/pillars/tokenomics); [CoinMarketCap ZIL](https://coinmarketcap.com/currencies/zilliqa/)
- **ETC:** trần ≤210,7 triệu theo ECIP-1017 (kịch bản xấu nhất); blog chính thức ước tính 199–210,7 triệu. Mỗi 5 triệu block phần thưởng giảm 20% ("fifthening"). Lưu hành khoảng 156–159 triệu, tức ~75% — [ECIP-1017](https://ecips.ethereumclassic.org/ECIPs/ecip-1017); [ETC blog 2023](https://ethereumclassic.org/blog/2023-02-09-ethereum-classic-course-8-ethereum-classics-monetary-policy); [CoinMarketCap ETC](https://coinmarketcap.com/currencies/ethereum-classic)
- **NEO:** trần cố định 100 triệu, đúc hết từ genesis. Lưu hành khoảng 70,5 triệu (~70,5%). GAS là token phụ; các nguồn mâu thuẫn về việc GAS có trần hay không. Tháng 4/2026 có tin các đồng sáng lập tranh chấp quyền kiểm soát khoảng 250 triệu USD token (chưa xác minh) — [altFINS NEO](https://altfins.com/crypto-screener/neo-neo); [coinranking NEO](https://coinranking.com/coin/cVaOmQWainv7g+neo-neo/about)
- **VET:** trần cố định 86,712,634,466 VET. Từ Hayabusa (2/12/2025, chuyển sang DPoS), chỉ VET đang stake mới sinh ra VTHO. VTHO không có trần, và phí giao dịch bị đốt (nguồn ghi 100% phí cơ bản, nguồn khác ghi 70%, hai số mâu thuẫn) — [VeChain: Economics of Staking](https://vechain.org/the-economics-of-staking-how-hayabusa-rewards-real-activity); [VTHO MiCA whitepaper](https://files.vechain.org/vechaincontainer/VTHO-White-Paper-MICAR.pdf); [Gate blog](https://www.gate.com/en-us/blog/vethor-vtho-deep-dive-how-hayabusa-reshaped-vechainthor-s-gas-mechanism-and-tokenomics)
- **FIL:** tài liệu chính thức ghi trần lưu hành tối đa 2 tỷ và nói con số này "sẽ không bao giờ đạt tới" vì có đốt phí. CoinGecko và DefiLlama ghi max = ∞. Lưu hành khoảng 838 triệu (41,9%) ngày 28/10/2026. Đợt vesting lớn kết thúc giữa tháng 10/2026, nên phát hành mới giảm khoảng 75%, còn khoảng 22 triệu FIL/năm từ phần thưởng block. Tổng đã đốt khoảng 43,1 triệu FIL — [Filecoin docs crypto-economics](https://docs.filecoin.io/getting-started/what-is-filecoin/crypto-economics.md); [KuCoin blog FIL issuance](https://www.kucoin.com/blog/th-fil-issuance-drops-75-percent-in-october-2026-as-filecoin-paid-onchain-demand-grows); [CoinGecko FIL tokenomics](https://www.coingecko.com/en/coins/filecoin/tokenomics)
- **EGLD:** MultiversX Foundation đề xuất bỏ trần 31,4 triệu, thay bằng lạm phát đuôi (coinspeaker ghi 9,47%/năm) và đốt 10% phí. Theo securities.io, đề xuất được thông qua ngày 1/11/2025, Staking V5 kích hoạt giai đoạn 1 ngày 2/12/2025. Lưu hành khoảng 28,7–30,7 triệu, tùy nguồn — [Coinspeaker "Broken Promises"](https://www.coinspeaker.com/broken-promises-multiversx-proposes-removing-egld-supply-cap/); [MultiversX blog Economic Evolution](https://multiversx.com/blog/the-multiversx-economic-evolution-a-blueprint-for-growth-and-strategic-expansion); [securities.io](https://www.securities.io/investing-in-elrond-egld-all-you-need-to-know/); [altFINS EGLD](https://altfins.com/crypto-screener/egld-multiversx)
- **ONT:** trần cố định 1 tỷ ONT. Token phụ ONG bị giảm từ 1 tỷ xuống 800 triệu (bỏ phiếu 28–31/10/2025, MainNet v3.0.0 ngày 1/12/2025), phát hành kéo dài khoảng 19 năm ở mức 1 ONG/giây. Các nguồn không thống nhất 200 triệu là bị đốt hay bị khóa — [CryptoPotato](https://cryptopotato.com/ontology-community-approves-ong-tokenomics-adjustment-proposal/); [ont.io founder letter](https://ont.io/news/letter-from-the-founder-ontologys-mainnet-upgrade/)
- **IOST:** CMC ghi max 90 tỷ. Lưu hành khoảng 35,4–37,3 tỷ (~39–41%). Đề xuất "brand revitalization" từng nhân đôi tổng cung. Lạm phát khoảng 7%/năm (một nguồn duy nhất). Đốt 70 triệu IOST ngày 8/9/2026 — [CoinMarketCap IOST](https://coinmarketcap.com/currencies/iostoken/); [Interactive Crypto](https://interactivecrypto.com/iost-s-70m-token-burn-sparks-87-rally-but-inflation-clouds-future-gains-sep-2026); [RootData IOST](https://www.rootdata.com/projects/detail/IOST?k=MTMw)
- **XTZ:** không có trần. Adaptive Issuance điều chỉnh theo tỷ lệ stake (mục tiêu 50%), trong biên 0,25%–10%/năm. Một nguồn ghi lạm phát khoảng 4,87%. Tổng cung khoảng 1,095–1,103 tỷ (dữ liệu giữa năm 2026) — [Octez docs adaptive issuance](https://octez.tezos.com/docs/alpha/adaptive_issuance.html); [Tezos Spotlight: Two years of AI](https://spotlight.tezos.com/two-years-of-adaptive-issuance/)
- **ATOM:** không có trần. Lạm phát thực tế khoảng 12,7%, cao hơn mức trần 10% mà quản trị đã duyệt. Ngày 30/11/2026, Cosmos Labs đăng bản nháp đề xuất sửa tham số minting (dự kiến lợi suất staking giảm từ ~19,5% xuống ~15,6%). Đây là bản đầu trong chuỗi 4 bản nháp tokenomics, chưa bỏ phiếu on-chain — [CoinStats](https://coinstats.app/news/fce82812aa901b1676b20db5148253d49920ba063a6fa8a168e49a8c7defa6a6_Cosmos-Hub-Inflation-Hits-127-Is-an-ATOM-Supply-Fix-Coming/); [Odaily](https://www.odaily.news/en/newsflash/540581); [Cosmos forum RFP tokenomics](https://forum.cosmos.network/t/request-for-proposals-atom-tokenomics-research/16508)
- **ONE:** tháng 8/2026 có lỗ hổng cho phép đúc trái phép ONE (The Block ghi 4 tỷ, Coinpaprika ghi 3 nghìn tỷ). Chuỗi được đề xuất rollback về checkpoint ngày 11/8/2026 — [The Block 12/8/2026](https://theblock.co/news/defi/2026-08-12-harmony-confirms-exploit-one-token-411527); [Coinpaprika](https://coinpaprika.com/news/harmony-roll-back-blockchain-erase-3-trillion/)
- **ICX:** kế hoạch dừng phát hành theo từng giai đoạn từ 16/2/2026. ICX được đổi 1:1 sang SODA (SODAX) cho tới 31/12/2026 — [ICON forum: phased halt to emissions](https://forum.icon.community/t/icon-network-phased-halt-to-emissions/4110); [KuCoin flash](https://www.kucoin.com/news/flash/icon-network-to-shut-down-permanently-by-december-31-2026-migrating-to-sodax)

### Inferences
- Theo tiêu chí "nguồn cung có giới hạn như Bitcoin", các coin đạt gồm QTUM, ZIL, ETC, NEO, VET và ONT (trần 1 tỷ). FIL chỉ đạt "trần mềm". EGLD **không còn đạt** dù CoinGecko có thể vẫn ghi 31,4 triệu, và đây đúng là loại dữ liệu cũ mà CLAUDE.md đã cảnh báo. ATOM và XTZ không đạt.
- IOST có ghi trần 90 tỷ, nhưng tiền lệ nhân đôi nguồn cung theo quản trị khiến "trần" này kém tin cậy.

### Gaps
- Chưa có số lưu hành của VET, ONT, ONE và ICX lấy từ nguồn đáng tin.
- Chưa có tài liệu chính thức xác nhận EGLD đã thật sự bỏ trần trên mainnet, và tỷ lệ lạm phát đuôi cuối cùng (9,47% là con số trong đề xuất).
- Chưa rõ tổng cung ONE sau rollback và sau khi chuyển sang ERC-20.

## Câu hỏi 3: Hoạt động GitHub (commit sau 2026-09-06), trạng thái niêm yết Binance và rủi ro

### Takeaway
10/13 coin có commit trong 90 ngày. **Harmony (ONE)** thì không: commit cuối ngày 3/9/2026 và dự án đang đóng L1. Kho goloop của **ICON (ICX)** trả về 404, và mạng sẽ đóng ngày 31/12/2026. **ICX đã bị Binance hủy niêm yết spot ngày 3/9/2026**. **ONE và ZIL bị gắn Monitoring Tag ngày 20/11/2026**. Nên loại ICX và ONE khỏi danh sách tiềm năng dài hạn. NEO có hoạt động ở nhánh `master-n3`, còn nhánh `master` gần như đứng yên.

### Cited Findings
**Commit mới nhất (xem ngày 2026-12-05):**
- ATOM: `cosmos/gaia`, ngày **25/11/2026** ("test: extend ML-DSA-65 light client integration tests") — [commits](https://github.com/cosmos/gaia/commits/main)
- FIL: `filecoin-project/lotus`, ngày **4/12/2026** ("tune libp2p connection limits") — [commits](https://github.com/filecoin-project/lotus/commits/master)
- ETC: `etclabscore/core-geth`, ngày **8/11/2026** (merge PR #707, chủ yếu sửa scanner và tài liệu) — [commits](https://github.com/etclabscore/core-geth/commits/master)
- VET: `vechain/thor`, ngày **11/11/2026** ("bump Go to 1.26.10"); bản thor 2.5.1 ra ngày 3/11/2026 — [commits](https://github.com/vechain/thor/commits/master)
- EGLD: `multiversx/mx-chain-go`, ngày **2/12/2026** — [commits](https://github.com/multiversx/mx-chain-go/commits/master)
- XTZ: `gitlab.com/tezos/tezos` (master), ngày **4/12/2026** — [GitLab commits feed](https://gitlab.com/tezos/tezos/-/commits/master)
- NEO: `neo-project/neo` nhánh `master-n3`, ngày **4/12/2026** ("Policy: emit AccountBlocked/AccountUnblocked events"). Nhánh `master` chỉ có commit ngày 22/10/2026 (copy SECURITY.md) và trước đó là 4/7/2026 — [master-n3](https://github.com/neo-project/neo/commits/master-n3); [master](https://github.com/neo-project/neo/commits/master)
- QTUM: `qtumproject/qtum`, ngày **28/10/2026** ("Bump version to 30.3") — [commits](https://github.com/qtumproject/qtum/commits/master)
- ONT: `ontio/ontology`, ngày **1/12/2026**; ngày 27/11/2026 có commit "update fork height and crypto" — [commits](https://github.com/ontio/ontology/commits/master)
- ZIL: `Zilliqa/zq2`, ngày **4/12/2026** (chủ yếu là hạ tầng/infra) — [commits](https://github.com/Zilliqa/zq2/commits/main)
- ONE: `harmony-one/harmony`, nhánh `dev` ngày **3/9/2026**, nhánh `main` ngày 19/8/2026 ("Mainnet Patch..."). **Không có commit trong 90 ngày** — [dev](https://github.com/harmony-one/harmony/commits/dev); [main](https://github.com/harmony-one/harmony/commits/main)
- ICX: `icon-project/goloop` trả về **HTTP 404** ngày 5/12/2026, cả trang repo lẫn trang commits — [github.com/icon-project/goloop](https://github.com/icon-project/goloop)
- IOST: `iost-official/go-iost`, ngày **3/11/2026** (bản 4.10.0) — [commits](https://github.com/iost-official/go-iost/commits/master)

**Trạng thái Binance và rủi ro:**
- **ICX:** Binance gắn Monitoring Tag ngày 11/8/2026, sau đó **hủy niêm yết spot ICX, SCRT và STORJ lúc 03:00 UTC ngày 3/9/2026**. Rút tiền mở tới 3/11. Binance từ chối hỗ trợ đổi ICX sang SODA (Kraken có hỗ trợ). Binance.US đã hủy niêm yết từ 6/4/2026 — [cryptoadventure](https://cryptoadventure.com/binance-to-delist-icx-scrt-and-storj-on-september-3/); [BeInCrypto](https://beincrypto.com/binance-delisting-icx-scrt-storj-all-time-lows/); [Binance.US](https://support.binance.us/en/articles/14433755-binance-us-will-delist-icon-icx-on-april-6-2026); [Kraken](https://support.kraken.com/gb/articles/icon-migration)
- **ICON đóng mạng ngày 31/12/2026.** SODAX thông báo ngày 25/5/2026 — [crypto.news](https://crypto.news/icon-network-to-shut-down-in-2026-as-icx-fully-migrates-to-sodax/) (theo trích dẫn tìm kiếm)
- **ONE:** Binance gắn Monitoring Tag ngày **20/11/2026**, cùng đợt với ZIL, BANK, INIT, MITO và THE — [CoinGabbar](https://www.coingabbar.com/en/binance-monitoring-tag-six-tokens); [Blockchain Reporter](https://blockchainreporter.net/binance-monitoring-tag-six-tokens/)
- Harmony bị khai thác lỗi đúc token tháng 8/2026. Ngày 6/9/2026, nhóm phát triển đề xuất **đóng hẳn L1** và phát hành lại ONE dưới dạng ERC-20 trên Ethereum để chuyển hướng sang dự án video AI. Hạn rút khỏi hợp đồng thông minh là 10/9/2026 — [The Block 6/9/2026](https://theblock.co/news/web3/2026-09-06-harmony-sunset-network-413635); [Cointelegraph](https://cointelegraph.com/news/harmony-proposes-shutting-down-layer-1-migrating-one-to-ethereum); [BeInCrypto](https://beincrypto.com/harmony-sunset-network-one-ethereum-migration/)
- Binance.US đã hoàn tất hỗ trợ chuyển ONE sang mạng Ethereum (ERC-20); trang không ghi ngày — [Binance.US help](https://support.binance.us/en/articles/17747421-binance-us-has-completed-the-harmony-one-network-migration)
- **ZIL:** Binance gắn Monitoring Tag ngày **20/11/2026**. Binance hỗ trợ chuyển ZIL từ mạng cũ sang Zilliqa EVM theo tỷ lệ 1:1; nạp/rút trên mạng cũ bị dừng từ 5/8. Có lỗi trong ứng dụng Zilliqa Ledger (tồn tại ở mọi phiên bản 2019–2026) và một sự cố bảo mật ở X-Bridge — [Coinranking](https://coinranking.com/news/zilliqas-zil-gets-binance-monitoring-tag-periodic-project-review); [crypto.news](https://crypto.news/binance-backs-zilliqa-evm-migration-as-legacy-zil-network-is-retired/) (theo trích dẫn tìm kiếm)
- Theo một phân tích, trong 60 token Binance gắn Monitoring Tag từ 2/1 đến 9/10/2026, có 35 token sau đó bị hủy niêm yết spot (số liệu của một nguồn, không chính thức) — [CoinStats](https://coinstats.app/news/857a929d009017d44408591d5ed3350e3c1392444d9ce1232b53bbe80e472ec0_Binance-Adds-Six-Tokens-to-Monitoring-Tag-Removes-Seed-Tag-for-Two/)
- **EGLD:** hard fork Supernova (block 600ms) dự kiến lên mainnet ngày 10/9/2026; quản trị duyệt với 99,64% phiếu vào tháng 1/2026 — [CryptoSlate](https://cryptoslate.com/a-major-layer-1-chain-will-pause-new-transactions-for-24-minutes-to-unlock-a-10x-speed-boost/); [Cointelegraph](https://cointelegraph.com/ecosystem/protocol-upgrade-decouples-consensus-from-execution-to-solve-scaling-bottlenecks)
- **IOST:** go-iost v4.0.0 ra giữa tháng 10/2026, là bản nâng cấp node bắt buộc — [Phemex](https://phemex.com/academy/what-is-iost)
- Khác: ngày 20/11/2026 Binance gỡ cặp GAS/TRY. Đây chỉ là gỡ một cặp, **không phải** hủy niêm yết GAS — [CoinGabbar](https://www.coingabbar.com/en/binance-spot-trading-pairs-removal-november-20-2026)

#### Tín hiệu còn sống và đánh giá của cộng đồng theo từng coin (mở rộng phạm vi theo yêu cầu người dùng)
Chú thích: Sống = các tín hiệu hoạt động ngoài GitHub; Cảm nhận = đánh giá của giới phân tích, truyền thông và cộng đồng (tích cực / trái chiều / tiêu cực).

**Bối cảnh chung:** Theo Electric Capital, số lập trình viên hoạt động hằng tháng trên toàn ngành giảm từ khoảng 31.000 (đỉnh năm 2022) xuống khoảng 23.600 (năm 2024) — [Electric Capital developer report 2024](https://www.developerreport.com/blog/newsletter-2024). Dữ liệu Artemis cho thấy số commit giảm khoảng 75% kể từ đầu 2025 — [Bitcoin.com News](https://news.bitcoin.com/blockchain-developer-commits-fall-75-since-2025-artemis-and-electric-capital-data-shows). Không tìm được số lập trình viên theo từng hệ sinh thái cho 13 coin này (xem Gaps).

**ATOM:**
- Sống: Cosmos Labs đăng cập nhật Hub hằng tuần và báo cáo quý (Q2/2026: "ba trụ cột, ba nhóm"). Thuê Gauntlet nghiên cứu tokenomics từ tháng 4/2026 — [Cosmos Quarterly #1](https://forum.cosmos.network/t/cosmos-quarterly-1-q2-26-three-pillars-three-teams/17200); [Hub Weekly Update #1](https://forum.cosmos.network/t/hub-weekly-update-1-may-14-2026/16960)
- Cờ đỏ: dự án bỏ ngang kế hoạch EVM gốc cho Hub (Blockworks). Lộ trình của Hub kéo dài 2 năm vẫn chưa chốt; cập nhật ngày 2/7/2026 tự nhận chỉ là "khám phá giai đoạn đầu" — [Blockworks](https://blockworks.co/news/cosmos-hub-native-evm-pivot); [Hub Weekly Update #8](https://forum.cosmos.network/t/hub-weekly-update-8-july-2-2026/17115)
- Cảm nhận: **trái chiều đến tiêu cực**. Bản thân Cosmos Labs thừa nhận "chưa giao tiếp đủ". Giới phân tích chưa thấy mối liên hệ rõ giữa Hub và giá trị ATOM. Nhiều dự án rời đi (ví dụ Noble chuyển sang L1 EVM độc lập) — [Cosmos forum: Chaos to Stability](https://forum.cosmos.network/t/from-chaos-to-stability-to-growth-the-plan-to-build-the-cosmos-hub-roadmap-in-public/16937); [BTC-Echo](https://www.btc-echo.de/news/wie-atom-um-seine-zukunft-kaempft-237448/)

**FIL:**
- Sống: Filecoin Onchain Cloud lên mainnet ngày 26/3/2026. Chiến lược 2026 chuyển trọng tâm từ mở rộng nguồn cung lưu trữ sang tăng giao dịch trả phí — [Filecoin blog: FOC live](https://filecoin.io/blog/filecoin-onchain-cloud-is-live-on-mainnet); [2026 Filecoin Network Strategy](https://filecoin.io/blog/the-2026-filecoin-network-strategy)
- Cờ đỏ: nhu cầu trả phí còn rất nhỏ. Từ 9/2025 đến 8/2026, nhà cung cấp lưu trữ nhận khoảng 31,3 triệu USD phần thưởng block, trong khi warm storage của FOC chỉ thu khoảng 1.676 USD (số liệu Bitquery qua Coinpaprika, một nguồn) — [Coinpaprika](https://coinpaprika.com/education/filecoin-vs-arweave)
- Cảm nhận: **trái chiều**. Điểm cộng: kỹ thuật đã giao hàng, áp lực bán từ vesting chấm dứt. Điểm trừ: kinh tế vẫn dựa vào trợ cấp — [Messari](https://messari.io/report/filecoin-solstice-and-the-shift-to-a-demand-driven-service-economy)

**ETC:**
- Sống: nâng cấp Olympia (ECIP-1111 đến 1114, gồm đốt phí kiểu EIP-1559 và quỹ ngân khố on-chain) đã kích hoạt trên testnet Mordor tháng 4/2026, mục tiêu lên mainnet cuối 2026. Tình trạng hiện tại chưa xác minh — [CMC community, Olympia April checkpoint](https://coinmarketcap.com/community/post/375062789); [ETC blog Olympia draft](https://ethereumclassic.org/blog/2025-07-04-olympia-upgrade-draft-review)
- Cờ đỏ: cộng đồng chia rẽ về Olympia — [ETC community call](https://cc.ethereumclassic.org/calls/50)
- Cảm nhận: **tiêu cực đến trái chiều**. BTC-Echo gọi ETC là "zombie trị giá hàng tỷ mà không ai dùng" — [BTC-Echo](https://www.btc-echo.de/news/der-milliarden-zombie-unter-den-kryptowaehrungen-ist-ethereum-classic-tot-235459/)

**VET:**
- Sống: lộ trình Renaissance được giao đều: Galactica, rồi Hayabusa (12/2025, DPoS), rồi Interstellar (VIP-255, bỏ phiếu 10–17/8/2026, hard fork dự kiến khoảng 16/9/2026 tại block khoảng 25,902,540, chưa xác nhận đã kích hoạt). Có "2026 Manifesto" — [VeChain: Interstellar sets course](https://vechain.org/vechain-renaissance-interstellar-sets-course); [VeChain 2026 manifesto](https://vechain.org/vechains-2026-manifesto); [CoinStats](https://coinstats.app/news/c34cd733b6684f06eff92c4ac12f46f72a87c9c68161622b325a33e8ec571c2c_VeChain-Interstellar-on-September-16-What-VET-Holders-Should-Check-Before-the-Hardfork)
- Cảm nhận: **lạc quan có thận trọng**. Bình luận chủ yếu đến từ blog của sàn và trang trading, thiếu dữ liệu sử dụng độc lập — [Bitrue](https://www.bitrue.com/blog/vet-price-after-interstellar-upgrade); [CoinAlertNews](https://coinalertnews.com/news/2026/09/09/vechain-vet-interstellar-upgrade-rally)

**EGLD:**
- Sống: Supernova (block 600ms) được quản trị duyệt với 99,64% phiếu, dự kiến lên mainnet ngày 10/9/2026. Dữ liệu tự công bố: 9,12 triệu tài khoản, 569 triệu giao dịch — [CryptoSlate](https://cryptoslate.com/a-major-layer-1-chain-will-pause-new-transactions-for-24-minutes-to-unlock-a-10x-speed-boost/); [MultiversX Telegram](https://t.me/s/MultiversXAnn/2613)
- Cờ đỏ: Foundation cắt giảm mạnh. Chi tiêu năm tài chính giảm từ 9,1 triệu USD (2024) xuống 7,7 triệu (2025), dự kiến 3,6 triệu (2026). Nhân sự giảm từ 125 (2024) xuống 85 (2025), dự kiến khoảng 50 (2026). Bitfinex hủy niêm yết (24/2/2026), KuCoin bỏ margin (6/3/2026). Dự án bỏ trần nguồn cung — [MultiversX State of the Foundation 2025](https://files.multiversx.com/MultiversX-State-of-the-Foundation-Report-2025.pdf); [CMC AI updates](https://coinmarketcap.com/cmc-ai/multiversx-egld/latest-updates)
- Cảm nhận: **tiêu cực/trái chiều**. Trên diễn đàn Agora có bài "MultiversX Governance is a bad lie" phản đối việc nhóm lõi tự sửa MIP-18. Coinspeaker gọi việc bỏ trần là "Broken Promises" — [Agora](https://agora.multiversx.com/t/multiversx-governance-is-a-bad-lie/463); [Coinspeaker](https://www.coinspeaker.com/broken-promises-multiversx-proposes-removing-egld-supply-cap/)

**XTZ:**
- Sống: đều đặn ra nâng cấp giao thức (Ushuaia là lần thứ 21, ngày 30/6/2026), có testnet Tezos X (Tezlink Shadownet, 26/1/2026) và Quantumnet — [Messari Q1 2026 qua Crypto-Economy](https://crypto-economy.com/?p=313480)
- Cờ đỏ: TVL của Etherlink lên đỉnh 83,3 triệu USD (2/11/2025) rồi rơi xuống 16,7 triệu (30/6/2026) khi hết thưởng. DeFi TVL của Tezos chỉ khoảng 18,3 triệu USD và phí chuỗi khoảng 84 USD/ngày (24/11/2026) — [CoinShares Tezos guide](https://etp.coinshares.com/insights/knowledge/tezos-guide/); [DefiLlama Tezos](https://defillama.com/chain/Tezos?currency=XTZ)
- Cảm nhận: **trái chiều**. Được đánh giá cao về kỹ thuật và quản trị (đặc biệt là hậu lượng tử). Mức sử dụng thực tế thấp và phụ thuộc vào khuyến khích.

**NEO:**
- Sống: Neo N3 vẫn được cập nhật (block 3 giây và điều chỉnh GAS tháng 4/2026; hard fork "Gorgon" đang chuẩn bị) — [altFINS NEO](https://altfins.com/crypto-screener/neo-neo)
- Cờ đỏ lớn: hai đồng sáng lập tranh chấp công khai từ cuối 2025. Erik Zhang cáo buộc Da Hongfei thiếu minh bạch tài chính Foundation; Da Hongfei phản bác rằng Zhang mới là người kiểm soát phần lớn quỹ và phiếu của consensus node. Hòa giải tại Hồng Kông ngày 26/1/2026 thất bại. Ngày 9/4/2026, Da Hongfei đề xuất tái cấu trúc Foundation. Da Hongfei rời mainnet từ 1/1/2026 để tập trung vào NeoX/SpoonOS — [Crypto Briefing](https://cryptobriefing.com/neo-founders-transparency-clash); [Invezz](https://invezz.com/news/2025/12/31/neo-co-founders-public-dispute-raises-alarm-over-governance-and-fund-control/); [Cointelegraph](https://cointelegraph.com/news/neo-founder-proposes-461m-overhaul-to-governance)
- Cảm nhận: **tiêu cực**. Truyền thông gọi đây là "nội chiến của Ethereum Trung Quốc" — [Cointelegraph Asia Express](https://cointelegraph.com/magazine/civil-war-china-ethereum-bitcoin-etfs-2026-asia-express)

**QTUM:**
- Sống: hard fork v29.1 ngày 11/1/2026 (gộp Bitcoin Core 27.2–29 và Pectra, thêm precompile BLS12-381). Có blog "Development Updates for 2026". Bản 30.3 ra cuối tháng 10/2026 — [Qtum blog v29.1](https://qtum.org/blog/whats-included-in-the-qtum-v291-hard-fork); [Qtum Dev Updates 2026](https://qtum.org/blog/qtum-development-updates-for-2026)
- Cảm nhận: **trung tính/ít được chú ý**. Không tìm thấy phân tích độc lập. Các dự án phụ (cầu USDC, dịch vụ AI tạo video) chỉ thấy trong tóm tắt AI của CMC — [CMC AI Qtum](https://coinmarketcap.com/cmc-ai/qtum/latest-updates)

**ONT:**
- Sống: MainNet v3.0.0 ngày 1/12/2025 (tokenomics ONG mới). Có lộ trình 2026 "Data sovereignty and human-centric AI" (11/3/2026) — [ont.io](https://ont.io/news/letter-from-the-founder-ontologys-mainnet-upgrade/); [Crypto Briefing](https://cryptobriefing.com/ontologys-2026-roadmap-targets-universal-data-sovereignty-and-human-centric-ai/)
- Cảm nhận: **không tìm thấy dữ liệu đáng tin** (xem Gaps).

**ZIL:**
- Sống: Zilliqa 2.0 (EVM) đã ra; mạng cũ ngừng hoạt động và chuyển 1:1 sang Zilliqa EVM — [crypto.news](https://crypto.news/zilliqa-transitions-to-2-0-with-full-evm-support-and-protocol-overhaul/)
- Cờ đỏ: lỗi ứng dụng Ledger tồn tại từ 2019 đến 2026, sự cố X-Bridge, Monitoring Tag (20/11/2026) (nguồn ở trên).
- Cảm nhận: **tiêu cực** (suy ra từ Monitoring Tag và các sự cố). Hết quota tìm kiếm nên không tìm thêm được nguồn phân tích.

**ONE:** đã chết về thực chất. L1 bị đề xuất đóng (6/9/2026) sau vụ khai thác lỗi, có Monitoring Tag. Cảm nhận: **rất tiêu cực** (nguồn ở trên).

**ICX:** đóng mạng ngày 31/12/2026, đã bị Binance hủy niêm yết, sàn won cuối cùng (Upbit) đóng ngày 19/10/2026 — [CryptoTicker](https://cryptoticker.io/en/icx-upbit-last-won-market-trading-close-exit/). Cảm nhận: **rất tiêu cực**.

**IOST:**
- Sống: go-iost v4.0.0 (10/2026) và v4.10.0 (3/11/2026). Đổi thương hiệu sang RWA được duyệt qua đề xuất cộng đồng Q1/2025. Chuyển thành L2 trên BNB Chain (OP Stack); trên L2 này BNB là token trả gas, không phải IOST — [BNB Chain L2 list](https://bnbchain.org/id-ID/layer-2); [Blockmedia](https://www.blockmedia.co.kr/archives/983911); [securities.io](https://www.securities.io/tl/investing-in-iost/)
- Cảm nhận: **tiêu cực/hoài nghi**. Cộng đồng nghi ngờ việc xoay sang AI/L2 chỉ để đu theo trào lưu. Lời hứa "100.000+ TPS" chưa bao giờ đạt được. Giá thường bơm ngắn rồi xả (nguồn review chất lượng thấp) — [coinclear](https://coinclear.pages.dev/layer1/iost)

### Inferences
- Tiêu chí 3 (commit trong 90 ngày): đạt gồm ATOM, FIL, ETC, VET, EGLD, XTZ, NEO (nhánh master-n3), QTUM, ONT, ZIL, IOST. Không đạt: ONE (3/9/2026, hụt khoảng 3 ngày) và ICX (không truy cập được kho; dự án đang đóng).
- Hoạt động của ETC (core-geth) và ZIL (zq2) gần đây phần lớn là việc vặt như bảo trì, infra, tài liệu. Có commit, nhưng phát triển giao thức không sôi động.
- Pipeline (`s4`) cần lưu ý chọn đúng nhánh: Neo (`master-n3`) và Harmony (`dev`) không dùng `master`/`main` làm nhánh phát triển chính. Tezos nằm trên GitLab, nên tìm kiếm GitHub có thể báo nhầm là "không hoạt động".
- Xếp hạng sơ bộ cho mục tiêu "chống lượng tử + khan hiếm + hoạt động": **không có coin nào đạt đủ cả 3**. XTZ mạnh nhất về lượng tử nhưng không có trần. ATOM có phần mềm hậu lượng tử nhưng lạm phát cao. QTUM, ZIL, ETC, NEO, VET khan hiếm và còn hoạt động nhưng không có kế hoạch lượng tử (ZIL còn bị Monitoring Tag). Nên loại ICX (đã hủy niêm yết, sắp đóng) và ONE (L1 đóng, Monitoring Tag).

### Gaps
- Không xác minh được trạng thái niêm yết Binance hiện tại cho từng coin từ trang thông báo chính thức của Binance; danh sách Monitoring Tag lấy từ báo chí. Chưa thấy ATOM, FIL, ETC, VET, EGLD, XTZ, NEO, QTUM, ONT, IOST nằm trong các danh sách Monitoring Tag năm 2026 tìm được, nhưng chưa kiểm tra toàn diện.
- Chưa rõ Harmony đã thật sự dừng mainnet và phát hành ERC-20 hay chưa; không có nguồn nào sau tháng 9/2026.
- Không biết kho goloop của ICON bị đổi tên, chuyển sang chế độ riêng tư hay bị xóa.
- Không xác nhận được Supernova của MultiversX đã kích hoạt thành công ngày 10/9/2026; các nguồn tìm được đều viết trước sự kiện.
- Không có số lập trình viên theo từng hệ sinh thái (Electric Capital 2025/2026) cho 13 coin này. Cần xem developerreport.com.
- **Đã hết quota tìm kiếm web của lượt này** (giới hạn chung 200 lượt), nên không tìm thêm được về cảm nhận cộng đồng cho ZIL, ONT, QTUM, cũng như số liệu địa chỉ hoạt động/giao dịch của phần lớn các coin. Muốn bổ sung thì phải chạy một lượt nghiên cứu mới.
- Chưa xác nhận được Interstellar (VET) và Olympia (ETC) đã lên mainnet hay chưa.
