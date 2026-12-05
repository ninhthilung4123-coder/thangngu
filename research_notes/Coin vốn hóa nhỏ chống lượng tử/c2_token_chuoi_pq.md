# C2: Token vốn hóa vừa/nhỏ trên Binance spot thuộc các chuỗi đi trước về hậu lượng tử (Sui, Aptos, NEAR, Tron, Stellar, Algorand), tính đến 2026-12-05

Ghi chú phương pháp (đọc trước):
- Toàn bộ dữ liệu lấy qua WebSearch (25 lượt). WebFetch bị chặn với `www.binance.com` và `cryptoslate.com` (lỗi ENOTFOUND, ngoài danh sách mạng cho phép), nên **không mở được trang niêm yết Binance để xác minh trực tiếp** trạng thái spot. Trạng thái Binance dưới đây dựa trên thông báo Binance được trích lại trong kết quả tìm kiếm và tin tức thứ cấp.
- Nhiều con số vốn hóa/lưu hành lấy từ trang tổng hợp (DefiLlama, CoinGecko, CoinMarketCap, MEXC, Coinranking...) **không ghi ngày rõ ràng**. Ghi "không rõ ngày" khi trang không có ngày. Không có số nào được xác minh tại đúng ngày 05/12/2026.
- Không kiểm tra được GitHub (WebFetch bị chặn, và không dùng gh CLI/API theo yêu cầu). Tiêu chí "commit trong 90 ngày" vẫn chưa xác minh với mọi token.

## Câu hỏi 1: Token nào thuộc các chuỗi này đang giao dịch spot trên Binance (xác nhận / loại)?

### Takeaway
Xác nhận có spot Binance: **Sui**: WAL, CETUS, HAEDAL. **Tron**: SUN, JST, WIN, BTT. Loại hoặc chưa xác nhận: DEEP (Binance chỉ có hợp đồng tương lai, không tìm thấy niêm yết spot), IKA và NS (không thấy trên Binance). Không tìm thấy token gốc nào khác ngoài L1 trên Binance spot cho Aptos, NEAR, Algorand, Stellar. Không token nào trong danh sách bị gắn Monitoring Tag ở đợt 20/11/2026.

### Cited Findings
**Sui**
- WAL (Walrus): lên Binance Alpha và Binance Spot tháng 10/2025 (tin ngày 10/10/2025) — [Daily Hodl/TipRanks press release](https://www.tipranks.com/news/newswire/wal-token-now-listed-on-binance-alpha-and-spot-exchanges); [Tekedia](https://www.tekedia.com/walrus-wal-token-listed-on-binance-spot-and-alpha/)
- CETUS: Binance niêm yết spot tháng 11/2024 với Seed Tag, cặp CETUS/USDT (cùng COW) — [Binance announcement](https://www.binance.com/en/support/announcement/binance-will-list-cow-protocol-cow-and-cetus-protocol-cetus-with-seed-tag-applied-2faa229be2ba4b758bbeb1859f63ba36); [CoinMarketCap Academy](https://coinmarketcap.com/academy/article/binance-listing-sends-sui-based-dex-token-surging-to-double-digit-gains)
- HAEDAL: dự án thứ 19 của HODLer Airdrops; lên Binance Alpha 29/4/2025, spot xác nhận 22/5/2025 — [OurCryptoTalk](https://ourcryptotalk.com/news/haedal-binance-listing-sui-defi-boost); [Odaily](https://www.odaily.news/en/post/5203358)
- DEEP (DeepBook): Binance mở hợp đồng vĩnh cửu DEEPUSDT ngày 22/4/2025 (đòn bẩy 50x). Chính thông báo ghi rằng niêm yết tương lai không đảm bảo niêm yết spot — [Binance Futures announcement](https://www.binance.com/en-AE/support/announcement/detail/96c5a17661a2488f894189ad4ab3cb83). Danh sách thị trường DEEPUSDT spot trên TradingView chỉ có KuCoin, Phemex, Bitget, không có Binance — [TradingView](https://tw.tradingview.com/symbols/DEEPUSDT/markets). **Mâu thuẫn**: một bài nói DEEP "vừa được niêm yết trên Binance Spot" — [Coinfomania](https://coinfomania.com/deep-token-surges-26-after-binance-move-and-upbit-listing-a-turning-point-for-altcoin-traders/). Không tìm thấy thông báo spot gốc của Binance.
- DEEP và WAL nằm trong lộ trình niêm yết Coinbase từ 2/2026 — [KuCoin News](https://www.kucoin.com/news/articles/coinbase-adds-deepbook-and-walrus-to-listing-roadmap-a-deep-dive-into-sui-ecosystem-infrastructure)
- IKA: niêm yết KuCoin, Bitget (Innovation Zone, 29/7/2025), LBank, CoinEx. Không tìm thấy niêm yết spot, Alpha hay Futures trên Binance — [Bitget](https://www.bitget.com/en/support/articles/12560603834201); [CoinGabbar](https://www.coingabbar.com/en/crypto-currency-news/ika-listing-on-kucoin-bitget-and-lbank-today-trade-clock-ticking). Lưu ý trùng mã: "IKA" trên CoinMarketCap còn là Linkka Finance (BSC/Polygon), khác dự án — [CoinMarketCap](https://coinmarketcap.com/currencies/linkka)
- NS (SuiNS): không có kết quả nào cho thấy niêm yết Binance (tìm chung với IKA) — [kết quả tìm kiếm không có trang liên quan; xem Gaps]

**Tron**
- Danh sách token Tron trên Binance spot tại 16/7/2025: TRX, SUN, BTT, WIN. APENFT (NFT), PePe, SUNDOG chỉ lên **Binance Alpha** (11/7/2025), không phải spot — [ChainCatcher](https://www.chaincatcher.com/en/article/2191701)
- JST: Binance gỡ cặp JST/BTC khỏi spot (dời từ 3/7 lên 1/7/2026). Binance nói việc gỡ cặp không phải hủy niêm yết token, token vẫn giao dịch ở cặp spot khác — [Phemex News](https://phemex.com/news/article/binance-to-delist-12-trading-pairs-ahead-of-schedule-91405). JST/BTC cũng bị gỡ khỏi isolated margin 2/2026 — cùng nguồn.
- Không thấy CETUS, SUN, WIN, BTT trong các đợt hủy niêm yết 2026 được nêu trong kết quả tìm kiếm (2/2026: ACA, CHESS, DATA, DF; 4/2026: 8 token; 7/2026: ALCX, ARDR, NFP, POND) — [Geo TV](https://www.geo.tv/latest/650139-binance-removes-several-spot-trading-pairs-heres-full-list); [CoinGape](https://coingape.com/binance-to-delist-eight-tokens-on-april-1/)
- Đợt Monitoring Tag 20/11/2026 thêm BANK, INIT, MITO, ONE, THE, ZIL. Không có token nào trong danh sách này — [Blockchain Reporter](https://blockchainreporter.net/binance-monitoring-tag-six-tokens/); [CoinGabbar](https://www.coingabbar.com/en/binance-monitoring-tag-six-tokens)

**Aptos / NEAR / Algorand / Stellar**
- Aptos: chỉ tìm thấy APT (spot từ 19/10/2022) và USDT trên mạng Aptos. Không thấy token hệ Aptos nào khác trên Binance spot — [Binance announcement](https://www.binance.com/en/support/announcement/1139c7e87dd84664abb62f73c5e1dea2); [Aptos forum](https://forum.aptosfoundation.org/t/binance-lists-usdt-on-aptos/14616)
- NEAR: hoạt động spot gần nhất là thêm cặp NEAR/U, NEAR/USD1 ngày 10/3/2026, chỉ cho NEAR — [The Coin Republic](https://www.thecoinrepublic.com/2026/03/09/binance-extends-support-to-bch-near-trx-rally-ahead/)
- Stellar: Binance thêm cặp XLM/U, XLM/USD1 ngày 23/6/2026, chỉ cho XLM. Không thấy token hệ Stellar/Algorand nào khác — [BitcoinWorld](https://bitcoinworld.co.in/binance-xlm-usd-spot-pairs-june-23/)

### Inferences
- Danh sách cuối cùng đủ điều kiện phân tích: 3 token Sui (WAL, CETUS, HAEDAL) và 4 token Tron (SUN, JST, WIN, BTT). DEEP nên ghi "chỉ có futures, chưa xác nhận spot" thay vì đưa vào danh sách spot.
- Với NEAR, Algorand, Stellar (ba chuỗi có tài khoản PQ thật trên mainnet), **không có token hệ sinh thái nào trên Binance spot**. Vì vậy các token trên Binance spot hiện chỉ "thừa hưởng" PQ ở mức testnet (Sui, Tron).

### Gaps
- Chưa xác minh trực tiếp trên binance.com (bị chặn) rằng WAL, CETUS, HAEDAL, SUN, JST, WIN, BTT vẫn còn cặp spot tại 05/12/2026. Nên chạy lại bằng API/exchangeInfo trong pipeline (`s1`) để xác nhận.
- DEEP spot trên Binance: nguồn mâu thuẫn, chưa có thông báo gốc.
- NS (SuiNS): không tìm được nguồn khẳng định có hay không.
- Tezos và token subnet Bittensor: không tìm kiếm riêng (hết ngân sách). Không thấy chúng xuất hiện trong bất kỳ kết quả niêm yết Binance nào.

## Câu hỏi 2: Tình trạng PQ của chuỗi chủ và token có giữ được trong tài khoản PQ không?

### Takeaway
Cả hai chuỗi chủ của các token đủ điều kiện (Sui, Tron) mới có chữ ký PQ ở **testnet**. Sui dùng address alias để đổi sang khóa ML-DSA mà giữ nguyên địa chỉ, nên về nguyên tắc coin WAL/CETUS/HAEDAL ở địa chỉ đó sẽ "theo" sang khi mainnet bật (dự kiến Q1/2027). Tron chưa công bố mainnet, và không nguồn nào nói rõ việc token TRC-10/TRC-20 trong tài khoản PQ.

### Cited Findings
- Sui: address alias cho phép đổi khóa ủy quyền sang khóa PQ mà giữ nguyên địa chỉ. Khóa ML-DSA dẫn xuất từ cụm từ khôi phục hiện có. Tài khoản ML-DSA lên testnet cuối 2026, mainnet Q1/2027 — [Analytics Insight](https://www.analyticsinsight.net/news/sui-prepares-quantum-safe-accounts-without-new-wallet-addresses); [The Block 6/8/2026](https://theblock.co/news/web3/2026-08-06-sui-post-quantum-signature-scheme-410968) (trích từ ghi chú nhóm B)
- Tron: bản GreatVoyage-v4.8.2-PQ1 triển khai trên Nile testnet khoảng 30/6/2026, hỗ trợ FN-DSA-512 (Falcon) và ML-DSA-44. FN-DSA-512 được kích hoạt trước — [Crypto Briefing](https://cryptobriefing.com/tron-post-quantum-signatures-testnet/); [KuCoin insight](https://www.kucoin.com/news/insight/TRX/6a569aa968a1d80007e637b1)
- Tron: tính năng bật qua Committee Proposal 20628, thông qua 2/7/2026 — [Mitrade](https://www.mitrade.com/insights/news/live-news/article-3-1871645-20260703); [MEXC News](https://www.mexc.com/news/1192699)
- Tron: kế hoạch ban đầu nhắm mainnet Q3/2026 (cần quản trị on-chain). Đến trang phát hành Nile cập nhật 8/10/2026 vẫn chỉ là testnet. Tài khoản PQ chưa hỗ trợ chuyển không phí gas, khôi phục BIP-39 và Ledger — [AltcoinBuzz](https://www.altcoinbuzz.io/tron-post-quantum-signatures-go-live-on-nile-testnet)
- Trạng thái chuỗi khác (do người giao việc cung cấp, không xác minh lại): NEAR ML-DSA-65 mainnet 7/2026; Algorand Falcon-1024 mainnet 8/2026; Stellar ML-DSA trong contract account Soroban 11/2026; Aptos SLH-DSA devnet.

### Inferences
- Trên Sui, coin là object thuộc về địa chỉ. Nếu alias giữ nguyên địa chỉ thì WAL/CETUS/HAEDAL không cần chuyển. Đây là suy luận từ cơ chế alias, chưa có nguồn nói riêng về token.
- Trên Tron, TRC-20 là số dư trong hợp đồng gắn theo địa chỉ, và TRC-10 (BTT) là số dư ở cấp tài khoản. Nếu tài khoản PQ dùng định dạng địa chỉ thông thường thì token sẽ giữ được. Chưa có nguồn xác nhận.
- Xếp hạng mức PQ "thừa hưởng" của token: Sui (testnet, mainnet có ngày dự kiến Q1/2027) > Tron (testnet, mainnet trễ hẹn Q3/2026, chưa có ngày mới).

### Gaps
- Không có nguồn nào nói về token TRC-10/TRC-20 hay Sui Coin<T> trong tài khoản PQ.
- Chưa tìm được tình trạng mainnet PQ của Tron sau 8/10/2026.

## Câu hỏi 3: Hồ sơ nguồn cung từng token (tiêu chí 2) và vốn hóa/FDV

### Takeaway
Nhóm Tron (SUN, JST, WIN, BTT) đã lưu hành gần như toàn bộ (≈81–100%) và có chương trình mua lại-đốt bằng doanh thu. JST đốt mạnh nhất (≈19% tổng cung trong 1 năm). Nhóm Sui: CETUS lưu hành ≈97% nhưng không có mua lại. WAL (≈50%) và HAEDAL (≈20–45%, nguồn mâu thuẫn) còn mở khóa nhiều năm (WAL đến 2033, HAEDAL đến 5/2028).

### Cited Findings
**WAL (Walrus, Sui)**
- Tổng cung tối đa 5 tỷ. Lịch mở khóa 27/3/2025–27/3/2033 (≈96 tháng, 97 đợt). Phân bổ: Community Reserve 43%, Early Contributors 20%, Subsidies 10%, Mysten Labs 10%, Investors 7%, airdrop tương lai 6%, airdrop đầu 4% — [CoinGlass vesting](https://www.coinglass.com/currencies/WAL/vesting); [Tokenomics.com](https://app.tokenomics.com/tokenomics/walrus/unlocks)
- Lưu hành ≈2,67 tỷ (≈53%) — [DefiLlama unlocks](https://defillama.com/unlocks/walrus-protocol). Mở khóa ≈1,75 triệu WAL/ngày (Early Contributors + Community Reserve), tiếp tục sang 2027. Đợt cliff gần nhất: 25/11/2026 (≈32,71 triệu, DefiLlama) hoặc 30/11/2026 (≈52,48 triệu, CoinGlass). **Hai nguồn lệch nhau.**
- Vốn hóa $63,82 triệu, FDV $119,48 triệu (DefiLlama, không rõ ngày, 2026). Snapshot khác: $76,79 triệu (DefiLlama), $93,36 triệu (Coinbase, giá ≈$0,04) — [DefiLlama token](https://defillama.com/token/WAL); [Coinbase](https://www.coinbase.com/price/sui-walrus)
- Cơ chế đốt: mô tả là "khi được triển khai", chưa chạy — [Yellow](https://yellow.com/asset/wal)

**CETUS (Cetus Protocol, Sui)**
- Tối đa 1 tỷ; lưu hành ≈973,9 triệu (≈97%) — [CoinGecko](https://www.coingecko.com/en/coins/cetus-protocol); [DefiLlama token](https://defillama.com/token/CETUS)
- FDV ≈$15,1 triệu; giá ≈$0,017; đáy mọi thời đại $0,014 ngày 5/2/2026 (DefiLlama, ≈11/2026) — [DefiLlama token](https://defillama.com/token/CETUS). Snapshot khác: vốn hóa ≈$17,2–17,5 triệu — [Invezz](https://invezz.com/markets/crypto/cetus/). Coinlore ghi lưu hành 846 triệu và vốn hóa $22,4 triệu (ngoại lệ) — [Coinlore](https://www.coinlore.com/coin/cetus-protocol)
- Không có mua lại/đốt. Giá trị trả cho holder qua xCETUS (staking chia doanh thu). DefiLlama ghi holder revenue = $0 — [Tokenomics.com](https://app.tokenomics.com/tokenomics/cetus-protocol/revenue); [DefiLlama](https://defillama.com/protocol/cetus?fees=true&tvl=false)

**HAEDAL (Haedal Protocol, Sui)**
- Tối đa 1 tỷ. Mở khóa 29/4/2025–28/5/2028 (31 đợt) — [Tokenomics.com](https://app.tokenomics.com/tokenomics/haedal/unlocks)
- Lưu hành **mâu thuẫn**: 195 triệu (DefiLlama, Tokenomics.com 7/2026, có vẻ là số lúc ra mắt), 366,25 triệu (MEXC, cập nhật 4/2026), 395,83 triệu (CoinMarketCap), 454,17 triệu (Coinranking). Tokenomist ghi còn khóa 59,91% (tức lưu hành ≈40%) — [DefiLlama](https://defillama.com/protocol/haedal); [MEXC](https://www.mexc.com/price/HAEDAL/tokenomics); [CoinMarketCap](https://coinmarketcap.com/currencies/haedal-protocol); [Coinranking](https://coinranking.com/coin/TZ5Buk74-+haedalprotocol-haedal/about); [Tokenomist](https://tokenomist.ai/haedal)
- Đội ngũ còn ≈150 triệu đang mở khóa (≈8,33 triệu/tháng đến 4/2028). Nhà đầu tư đã mở khóa xong vào cuối 9/2026 (blog thứ cấp) — [Phemex blog](https://phemex.com/blogs/haedal-price-prediction-2026-2030)
- Vốn hóa ≈$3,91 triệu / FDV ≈$20,05 triệu, giá ≈$0,02 (DefiLlama, dùng lưu hành 195 triệu, không rõ ngày). MEXC (4/2026): vốn hóa ≈$10,13 triệu, FDV ≈$27,66 triệu — [DefiLlama](https://defillama.com/protocol/haedal); [MEXC](https://www.mexc.com/price/HAEDAL/tokenomics)

**SUN (SUN.io, Tron)**
- Tổng/tối đa ≈19,9 tỷ (sau đổi mệnh giá 1:1000 từ 19,9 triệu); lưu hành ≈19,18–19,26 tỷ (≈96–97%) — [CoinGecko](https://www.coingecko.com/en/coins/sun-token); [CoinDesk](https://www.coindesk.com/price/sun-token)
- Vốn hóa ≈$284,6 triệu (DefiLlama) đến ≈$375,8 triệu (Blockworks), không rõ ngày. FDV ≈ vốn hóa vì lưu hành ≈97% — [DefiLlama](https://defillama.com/token/sun); [Blockworks](https://blockworks.com/price/sun-token)
- Mua lại-đốt: vòng 52 ngày 27/10/2026 đốt >7,23 triệu SUN. Tổng đốt từ 15/12/2021: 685.780.165 SUN (≈3,4% của 19,9 tỷ; tự tính). Nguồn tiền: toàn bộ doanh thu SunPump (từ 4/9/2024), phí SunSwap V2, doanh thu SunX (từ vòng 50) — [CryptoSlate](https://cryptoslate.com/sun-io-completes-52nd-buyback-and-burn-total-sun-burned-surpasses-685m-as-sunswap-accelerates-ecosystem-integrations/); [Mitrade](https://www.mitrade.com/insights/news/live-news/article-3-2203389-20261028)
- Vòng 50 (25/4/2026): 18.835.780 SUN; vòng 51 (25/7/2026): >9,02 triệu SUN — [TechFlow](https://techflowpost.com/en-US/article/34909)
- SunPerp cam kết 100% doanh thu cho mua lại SUN — [Crypto Briefing](https://cryptobriefing.com/sunperp-commits-full-revenue-sun-token-buyback/?rand=59535)
- **Lệch số**: chi tiết theo mảng (SunSwap V2 388,0 triệu; SunPump 285,9 triệu; SunX 11,9 triệu) khác giữa các bài.

**JST (JUST / JustLend DAO, Tron)**
- Tối đa 9,9 tỷ. Mua lại-đốt từ 10/2025, 5 vòng. Vòng 5 (16/10/2026) đốt ≈170,7 triệu JST (≈1,72%, ≈$23,53 triệu). Tổng ≈1,881 tỷ JST (>19% tổng cung), >$100 triệu lấy từ doanh thu JustLend — [CryptoSlate](https://cryptoslate.com/just-completes-5th-jst-buyback-burn-over-170m-tokens-23-53m-burned-ahead-of-major-deflationary-upgrade/)
- Tổng đốt luỹ kế các vòng trước: 1,085 tỷ (10,96%, 1/2026); 1,356 tỷ (13,70%, 16/4/2026); 1,711 tỷ (17,29%, 15/7/2026) — [KuCoin flash](https://www.kucoin.com/news/flash/jst-completes-second-token-buyback-and-burn-destroying-10-96-of-total-supply); [KuCoin flash](https://www.kucoin.com/news/flash/jst-completes-21-3m-buyback-and-burn-total-supply-reduced-by-13-7); [CryptoSlate](https://cryptoslate.com/jst-hits-record-deflationary-milestone-over-355m-tokens-burned-as-justlend-dao-revenue-fuels-value-appreciation/)
- Lưu hành/tổng: ≈8,02 tỷ (Coinranking, ≈giữa 11/2026), các nguồn khác 8,19–8,54 tỷ (cũ hơn, trước một số vòng đốt) — [Coinranking](https://coinranking.com/coin/umM11dFs9+just-jst?tab=centralized); [CryptoSlate](https://cryptoslate.com/coins/just/); [CoinDesk](https://www.coindesk.com/price/jst)
- Vốn hóa $859,8 triệu (3/8/2026); CoinGecko $754,5 triệu (hạng 76, không rõ ngày); Coinbase vốn hóa $792,83 triệu / FDV $918,68 triệu (không rõ ngày) — [Coinbase](https://www.coinbase.com/price/just); [CoinGecko](https://www.coingecko.com/en/coins/just/usd)
- Vòng 1 có nhiều số khác nhau (≈556 / 559 / 559,9 triệu) — [KuCoin flash](https://www.kucoin.com/news/flash/justlend-dao-destroys-525m-jst-tokens-in-major-burn-event)

**WIN (WINkLink, Tron)**
- Tổng ≈999 tỷ. Lưu hành 926,3 tỷ (CoinDesk/CoinGecko) hoặc ≈993,7 tỷ (Blockworks/The Block). Vốn hóa ≈$54,7–60,0 triệu, không rõ ngày. TradingView ghi $21,8 triệu (ngoại lệ) — [CoinDesk](https://www.coindesk.com/price/win); [Blockworks](https://blockworks.co/price/win); [Benzinga](https://benzinga.com/quote/WIN-USD)
- 100% doanh thu dịch vụ oracle dùng mua lại-đốt WIN — [Phemex News](https://phemex.com/news/article/winklink-launches-longterm-win-token-buyback-and-burn-plan-91957)
- **Mâu thuẫn**: một bài nói đợt đốt đầu tiên 19/10/2026 hủy ≈67,36 tỷ WIN (6,74%) — [CryptoSlate](https://cryptoslate.com/?p=574175); trang CMC AI ghi "dự kiến bắt đầu Q4/2026", chưa xác nhận đợt nào — [CoinMarketCap AI](https://coinmarketcap.com/cmc-ai/wink/latest-updates/)

**BTT (BitTorrent [New], TRC-10 trên Tron)**
- Tối đa 990 nghìn tỷ; lưu hành ≈965–987 nghìn tỷ (≈97–100%). Vốn hóa ≈$269 triệu (CoinGecko) đến ≈$343 triệu (CoinMarketCap), không rõ ngày — [CoinGecko](https://coingecko.com/en/coins/bittorrent); [CoinMarketCap](https://coinmarketcap.com/currencies/bittorrent-new/); [Cointelegraph](https://cointelegraph.com/price-indexes/bittorrent)
- Chương trình mua lại-đốt công bố 6/7/2026: toàn bộ doanh thu dịch vụ phi tập trung, đốt theo quý từ Q3/2026 — [crypto.news](https://crypto.news/bittorrent-unveils-long-term-btt-buyback-and-burn-program-for-q3-2026/)
- Đợt đầu 16/10/2026: 21.621.611.570.729,6 BTT (≈$7,60 triệu, ≈2,18% nguồn cung) gửi vào địa chỉ black-hole — [CryptoSlate](https://cryptoslate.com/bittorrent-ushers-in-next-gen-web3-infrastructure-with-strategic-rebrand-and-inaugural-btt-burn/); [Bitcoinist](https://bitcoinist.com/bittorrent-ushers-in-next-gen-web3-infrastructure-with-strategic-rebrand-and-inaugural-btt-burn/amp/)
- Thông cáo của TRON: các chương trình mua lại-đốt JST, SUN, BTT, WIN đã vượt $120 triệu (nguồn quảng bá) — [Cointelegraph press release](https://cointelegraph.com/press-releases/tron-accelerates-deflationary-flywheel-as-total-token-burns-cross-120m)

**DEEP (chỉ để tham khảo, chưa xác nhận spot Binance)**
- Tối đa 10 tỷ. Lưu hành mâu thuẫn: 2,5 tỷ (Tokenomist/Tokenomics.com) hoặc ≈6,01 tỷ (CoinGlass; CMC 12/11/2026). Phát hành liên tục ≈29,13 triệu/tuần; vesting đến 9–10/2031 — [DefiLlama](https://defillama.com/unlocks/deepbook); [CoinGlass](https://www.coinglass.com/currencies/DEEP/vesting); [Tokenomics.com](https://app.tokenomics.com/tokenomics/deepbook/unlocks)

### Inferences
- Bảng tóm tắt nguồn cung (≈ cuối 2026, số không đồng bộ ngày):

| Token | Chuỗi | Trần cứng | % lưu hành | Mở khóa còn lại | Đốt/mua lại | Vốn hóa (snapshot) |
|---|---|---|---|---|---|---|
| WAL | Sui | 5 tỷ | ≈53% | đến 3/2033 | chưa chạy | ≈$64–93 triệu; FDV ≈$119 triệu |
| CETUS | Sui | 1 tỷ | ≈97% | gần như xong | không | ≈$15–17 triệu |
| HAEDAL | Sui | 1 tỷ | 20–45% (mâu thuẫn) | đội ngũ đến 4/2028 | không thấy | ≈$4–10 triệu; FDV ≈$20–28 triệu |
| SUN | Tron | ≈19,9 tỷ | ≈97% | ≈không | có, 52 vòng, ≈3,4% đã đốt | ≈$285–376 triệu |
| JST | Tron | 9,9 tỷ | ≈81% (8,02/9,9) | (phần còn lại không rõ lịch) | có, ≈19% đã đốt trong 1 năm | ≈$755–860 triệu (mid-cap) |
| WIN | Tron | ≈999 tỷ | ≈93–99% | ≈không | có từ Q4/2026 (6,74%?) | ≈$55–60 triệu |
| BTT | Tron | 990 nghìn tỷ | ≈97–100% | ≈không | có, đợt đầu 2,18% | ≈$269–343 triệu |

- JST không còn là "vốn hóa nhỏ" (≈$0,75–0,86 tỷ). WIN, CETUS, HAEDAL thuộc nhóm vi mô (<$100 triệu).
- Gần như mọi token trên đều có "trần" danh nghĩa. Rủi ro pha loãng chỉ đáng kể ở WAL (≈47% chưa lưu hành) và HAEDAL.

### Gaps
- Không có snapshot vốn hóa/FDV nào ghi đúng ngày 05/12/2026. Cần lấy lại từ CoinGecko/CMC trong pipeline.
- HAEDAL: con số lưu hành thật đang mâu thuẫn mạnh (195 triệu đến 454 triệu).
- JST: phần ≈1,9 tỷ chưa lưu hành còn lại là bao nhiêu sau đốt, và lịch phát hành (nếu có), chưa rõ.
- WIN: đợt đốt 19/10/2026 chưa được xác nhận bởi nguồn chính thức.

## Câu hỏi 4: Dự án còn sống và được đánh giá tốt không (tiêu chí 3)?

### Takeaway
Bộ Tron (SUN, JST, BTT, WIN) có doanh thu thật được chuyển thành mua lại-đốt định kỳ trong 2026, nhưng đều thuộc hệ sinh thái Justin Sun (rủi ro tập trung). WAL có sử dụng thật (≈450–467TB dữ liệu năm đầu, quỹ $140 triệu) nhưng doanh thu ghi nhận rất nhỏ. CETUS suy giảm mạnh sau vụ hack 5/2025 (TVL từ $213 triệu xuống ≈$17 triệu). HAEDAL nhỏ, TVL ≈$30 triệu.

### Cited Findings
- WAL: mainnet từ 27/3/2025, >100 node lưu trữ — [Walrus GitHub blog](https://raw.githubusercontent.com/MystenLabs/walrus/main/docs/blog/06_mainnet.mdx). Năm đầu lưu >450TB (Decrypt) / 467TB (Sui), lớn thứ 2 trong mảng lưu trữ phi tập trung theo tổng dung lượng; đối tác Team Liquid, Decrypt, Allium (65TB, Q1/2026) — [Sui blog](https://blog.sui.io/celebrating-walrus-one-year-anniversary/); [Decrypt](https://decrypt.co/?p=362558)
- WAL: quỹ Walrus Foundation gọi vốn $140 triệu (dẫn đầu Standard Crypto; a16z crypto, Electric Capital). Managing Executive: Rebecca Simmonds — [Decrypt](https://decrypt.co/?p=362558)
- WAL: phí 30 ngày ≈$3.062; doanh thu giao thức quý gần nhất ≈$1,58K (đỉnh quý ≈$380K). DefiLlama lưu ý phí lưu trữ bị khóa và chia dần cho nhà cung cấp, nên con số này không phản ánh hết dòng tiền — [DefiLlama](https://defillama.com/protocol/walrus-protocol)
- CETUS: bị hack 5/2025, thiệt hại ≈$223–260 triệu; cam kết hoàn 100% — [Elliptic](https://www.elliptic.co/zh/insights/cetus-protocol-hacked-for-more-than-200-million/); [BloomingBit](https://en.bloomingbit.io/feed/news/88625)
- CETUS: TVL $17,01 triệu (20/11/2026), giảm 36,8%/30 ngày; $45,18 triệu (31/12/2025); $213,14 triệu (31/12/2024); đỉnh $268,21 triệu (23/11/2024). Phí 30 ngày $356.026, doanh thu giao thức $71.204. Doanh thu gộp 90 ngày giảm 39% ($2,3 triệu xuống $1,4 triệu) — [DefiLlama](https://defillama.com/protocol/cetus); [Tokenomics.com](https://app.tokenomics.com/tokenomics/cetus-protocol/revenue)
- HAEDAL: TVL ≈$30,52 triệu (DefiLlama, không rõ ngày) — [DefiLlama](https://defillama.com/protocol/haedal)
- SUN: TVL hệ SUN ≈$528,38 triệu (DefiLlama, không rõ ngày) — [DefiLlama](https://defillama.com/protocol/sun). Mua lại-đốt đều đặn mỗi quý, có thêm SunX, SunPerp — [CryptoSlate](https://cryptoslate.com/sun-io-completes-52nd-buyback-and-burn-total-sun-burned-surpasses-685m-as-sunswap-accelerates-ecosystem-integrations/)
- JST: >$100 triệu doanh thu JustLend đã dùng cho mua lại-đốt (10/2025–10/2026) — [CryptoSlate](https://cryptoslate.com/just-completes-5th-jst-buyback-burn-over-170m-tokens-23-53m-burned-ahead-of-major-deflationary-upgrade/)
- BTT: đổi thương hiệu, sách trắng AI và đốt đợt đầu 10/2026 — [crypto.news](https://crypto.news/bittorrent-btt-burn-ai-whitepaper/)
- Bối cảnh rủi ro Binance: một phân tích bên thứ ba cho rằng 35/60 token bị gắn tag năm 2026 sau đó bị hủy niêm yết spot (không phải số chính thức) — [Blockchain Reporter](https://blockchainreporter.net/binance-monitoring-tag-six-tokens/)

### Inferences
- **Tổ hợp tốt nhất theo 3 tiêu chí** (sự kiện, không phải khuyến nghị đầu tư):
  1. **JST (Tron)**: gần hết đã lưu hành, đốt ≈19% trong 1 năm bằng doanh thu cho vay thật. Nhưng PQ của Tron mới ở testnet, chưa có ngày mainnet; và không còn là vốn hóa nhỏ.
  2. **SUN và BTT (Tron)**: gần như lưu hành 100%, mua lại bằng doanh thu. Tốc độ đốt của SUN chậm (≈3,4% tổng trong ≈5 năm). BTT mới đốt đợt đầu.
  3. **WAL (Sui)**: chuỗi chủ có lộ trình PQ rõ nhất trong nhóm (mainnet Q1/2027, giữ nguyên địa chỉ) và sản phẩm có người dùng thật. Nhưng nguồn cung còn pha loãng ≈47% đến 2033, chưa có đốt, doanh thu ghi nhận nhỏ.
  4. **CETUS (Sui)**: nguồn cung gần như đã mở khóa hết, nhưng dự án suy giảm rõ (TVL, doanh thu giảm; không có giá trị trả về cho holder ngoài xCETUS).
  5. **HAEDAL, WIN**: vốn hóa vi mô; HAEDAL còn mở khóa, số liệu nguồn cung mâu thuẫn.
- Rủi ro chung: cả 4 token Tron đều do hệ sinh thái Justin Sun điều hành, và các con số đốt chủ yếu đến từ thông cáo báo chí/bài tài trợ (CryptoSlate press, Cointelegraph press release).

### Gaps
- Hoạt động GitHub 90 ngày (sau ≈06/09/2026) chưa xác minh với bất kỳ token nào (WebFetch bị chặn, không dùng API GitHub).
- Doanh thu JustLend, SunSwap, WINkLink, BitTorrent theo DefiLlama/Token Terminal chưa lấy được số riêng.
- Đánh giá cộng đồng/cảm nhận (sentiment) 2026 cho từng token chưa có nguồn độc lập, ngoài thông cáo của dự án.
- Đội ngũ: chỉ có thông tin cho Walrus Foundation. Chưa tìm thông tin đội ngũ Haedal/Cetus năm 2026.
