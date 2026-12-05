# Nhóm B: 12 layer-1 có tín hiệu hậu lượng tử (NEAR, CKB, ALGO, SUI, APT, HBAR, ZEC, XLM, IOTA, ICP, SEI, TIA). Đối chiếu 3 tiêu chí, tính đến 2026-12-05

Phương pháp: tìm trên web (blog, tài liệu chính thức, báo crypto) và đọc trang commit trên github.com bằng WebFetch vào 2026-12-05. Lưu ý quan trọng:
- **Không kết nối được** `api.coingecko.com`, `api.binance.com`, `blog.sei.io`, `www.autheo.com` vì bị chặn mạng trong phiên này. Vì vậy số lượng lưu hành lấy từ các trang tổng hợp và báo chí, kèm ngày của từng số liệu. Trạng thái niêm yết trên Binance cũng chưa kiểm tra trực tiếp được.
- Nhiều nguồn là báo crypto hoặc trang tổng hợp (KuCoin, MEXC, Crypto Briefing). Nguồn nào là nguồn chính thức thì có ghi rõ.
- `known_pq.json` được dùng làm điểm xuất phát. Chỗ nào khác với file đó được đánh dấu **[SỬA known_pq]**.

---

## Câu hỏi 1: Mức sẵn sàng hậu lượng tử (PQ) của từng coin: trạng thái, thuật toán, ngày, nguồn

### Takeaway
Bốn chuỗi đã có chữ ký PQ **cho tài khoản người dùng trên mạng chính**:
- **NEAR**: ML-DSA-65, từ 20/7/2026, giữ nguyên địa chỉ.
- **Algorand**: tài khoản Falcon-1024, bản v5.0.0 ngày 16/8/2026. State proofs dùng Falcon từ 2022.
- **CKB**: lock script SPHINCS+, triển khai 2025, ví Quantum Purse ra 2/2026. Chỉ dùng được qua ví tùy chọn.
- **Stellar**: hàm xác minh ML-DSA trong Soroban (CAP-87, Protocol 30). Bỏ phiếu mạng chính ngày 23/11/2026. Chỉ dùng cho tài khoản hợp đồng; chữ ký giao dịch gốc vẫn là Ed25519.

Các chuỗi còn lại:
- **Aptos**: SLH-DSA mới chạy trên devnet.
- **Sui**: mới có lộ trình (két SLH-DSA dự kiến lên mạng chính cuối 2026, tài khoản ML-DSA dự kiến Q1/2027).
- **Zcash**: đã có ghi chú "có thể khôi phục trước lượng tử" trên mạng chính. Đây **không phải** chữ ký PQ.
- **Hedera**: lộ trình FN-DSA, dự kiến 2027.
- **Sei**: SIP-5 mới là bản nháp.
- **IOTA, ICP, Celestia**: không tìm thấy kế hoạch PQ cho sổ cái chính.
- Riêng IOTA có ML-DSA thử nghiệm trong IOTA Identity, nhưng không dùng cho tài khoản.

### Cited Findings

**NEAR: live (mainnet), ML-DSA-65 (FIPS 204, lattice), 20/7/2026**
- Bản nâng cấp mạng 2.13 lên mạng chính ngày 20/7/2026, thêm chữ ký ML-DSA-65 (FIPS-204). Người dùng đổi khóa tài khoản sang ML-DSA bằng NEAR CLI và giữ nguyên địa chỉ — [Crypto Briefing](https://cryptobriefing.com/near-protocol-post-quantum-key-support/); [PR Newswire qua Webull](https://www.webull.com/news/15259913496765440)
- Fireblocks đã thử đổi một tài khoản từ Ed25519 sang ML-DSA-65 bằng 2 giao dịch, giữ nguyên địa chỉ. **Lưu ý:** known_pq ghi "1 giao dịch" — [Fireblocks](https://www.fireblocks.com/blog/post-quantum-key-rotation-ml-dsa-near)
- **Đồng thuận chưa PQ:** khóa validator vẫn dùng đường cong cũ để sản xuất khối. CTO cho rằng ML-DSA quá lớn cho đồng thuận. Mục tiêu đồng thuận an toàn lượng tử là cuối 2027 — [Mitrade 8/2026](https://www.mitrade.com/insights/news/live-news/article-3-2029401-20260825)
- Kích thước: chữ ký ML-DSA-65 khoảng 3.300 byte, so với 64 byte của Ed25519 — [Webull/PRN](https://www.webull.com/news/15259913496765440)
- Nhãn: lattice = có, linh hoạt mã hóa = có (đổi khóa giữ địa chỉ qua access key), hàm băm = không.

**CKB (Nervos): live (mainnet, ví tùy chọn), SPHINCS+ (FIPS 205, hàm băm), triển khai 2025, công bố ví 2/2026**
- Tài liệu chính thức: "In 2025, the CKB team started to deploy SPHINCS+ Lock Script on the CKB mainnet". Mã hóa là lock script chạy trên CKB-VM nên thay được mà không cần fork — [docs.nervos.org](https://docs.nervos.org/docs/ckb-features/native-quantum-resistance)
- Đầu tháng 2/2026, Nervos thông báo đã triển khai SPHINCS+ và ra ví Quantum Purse (ví desktop tự lưu ký) — [Chainwire 2/2/2026](https://chainwire.org/2026/02/02/nervos-ckb-adapts-with-post-quantum-protection-via-sphincs/)
- Hỗ trợ 12 bộ tham số SPHINCS+. Mã đã được ScaleBit kiểm toán — [cryptape/quantum-resistant-lock-script qua ecosyste.ms](https://awesome.ecosyste.ms/projects/github.com%2Fcryptape%2Fquantum-resistant-lock-script)
- **Mâu thuẫn:** một bản README của cryptape mà trang tổng hợp lưu lại ghi code_hash mainnet (Mirana) là "not deployed". Có thể bản đó đã cũ — [ecosyste.ms](https://awesome.ecosyste.ms/projects/github.com%2Fcryptape%2Fquantum-resistant-lock-script). Ngược lại, [qrindex](https://qrindex.pages.dev/projects/nervos-network/) nói đã có code_hash trên mạng chính kiểm chứng được.
- Mỗi cell an toàn lượng tử cần tối thiểu 73 CKB. Hiện chỉ một ví (Quantum Purse, do cộng đồng làm, có cảnh báo "use at your own risk") hỗ trợ — [talk.nervos.org AMA](https://talk.nervos.org/t/quantum-purse-ama-recap-questions-welcome-ama/9828); [qrindex](https://qrindex.pages.dev/projects/nervos-network/)

**Algorand: live (mainnet), Falcon-1024 (lattice, FN-DSA), tài khoản từ 16/8/2026; state proofs từ 2022**
- Lộ trình 6/2026: tài khoản PQ gốc đến trong bản phát hành Q3/2026, Falcon-1024 trước, Falcon-512 sau. Mục tiêu "broad quantum resilience" cuối 2027 — [algorand.co roadmap](https://algorand.co/blog/algorand-post-quantum-cryptography-roadmap)
- Bài blog Algorand v5.0.0 (16/8/2026) cho biết bản nâng cấp đưa vào tài khoản Falcon-1024 gốc — [algorand.co v5.0.0](https://algorand.co/blog/algorand-v5.0.0-is-here.-heres-what-it-means-for-you)
- Tài khoản Falcon đã đạt ngưỡng chấp thuận của mạng, được SDK, AlgoKit và Pera Wallet hỗ trợ, và tạo được từ cụm 25 từ quen thuộc — [algorand.co/technology/post-quantum](https://algorand.co/technology/post-quantum)
- Falcon-512 và multisig PQ dự kiến cuối 2026, **chưa xác nhận đã ra mắt** — [Forklog](https://forklog.com/en/algorand-unveils-post-quantum-security-plan-for-2027/)
- State Proofs dùng Falcon trên mạng chính từ 2022. Giao dịch đầu tiên ký hoàn toàn bằng Falcon diễn ra 11/2025 — [IBTimes](https://www.ibtimes.com/algorand-wants-quantum-proof-2027-three-years-before-nsa-3804327)
- Tầng đồng thuận (VRF/Ed25519) vẫn là mật mã cổ điển. Đây là ghi chú sẵn có trong known_pq; lộ trình nhắm 2027 — [algorand.co roadmap](https://algorand.co/blog/algorand-post-quantum-cryptography-roadmap)

**Stellar (XLM): live (mainnet) cho tài khoản hợp đồng Soroban, ML-DSA-44/65, Protocol 30 "Bell" (CAP-87), bỏ phiếu mạng chính 23/11/2026**
- Kế hoạch Quantum Preparedness của SDF, công bố 9/6/2026. Giai đoạn 1 thêm hàm xác minh ML-DSA-44 và ML-DSA-65 vào Soroban, cho phép ví chuyển sang tài khoản hợp đồng an toàn lượng tử mà không đổi địa chỉ hay số dư — [stellar.org](https://stellar.org/blog/foundation-news/introducing-the-quantum-preparedness-plan)
- Thứ tự: testnet bỏ phiếu 3/11, mạng chính bỏ phiếu 23/11/2026 lúc 17:00 UTC — [crypto.news](https://crypto.news/stellar-protocol-30-bell-upgrade-goes-live-on-testnet-ahead-of-mainnet-vote/); [Coinranking](https://coinranking.com/news/stellar-sets-november-23-mainnet-vote-bell-protocol-30)
- Theo báo chí, Protocol 30 đã kích hoạt trên mạng chính với hàm ML-DSA cho ví thông minh. Đổi khóa không đổi địa chỉ dự kiến năm 2027 — [Coingape](https://coingape.com/block-of-fame/pulse/stellar-activates-bell-protocol-30-upgrade-begins-work-on-quantum-resistant-signatures/); [Phemex](https://phemex.com/news/article/stellar-deploys-postquantum-signatures-via-protocol-30-plans-key-rotation-without-address-change-in-2027-101820). **Chưa đối chiếu được với thông báo chính thức của SDF.**
- Chữ ký giao dịch cấp mạng vẫn là Ed25519. Giai đoạn sau mới bỏ Ed25519, chưa có ngày — [Blockonomi](https://blockonomi.com/is-stellar-xlm-going-quantum-resistant-here-is-what-the-new-roadmap-says/)
- Dự án cộng đồng (chỉ là tài trợ SCF, không phải tính năng của mạng): ví Nebula dùng XMSS qua ZK proof, rút tiền PQ trên testnet ngày 12/3/2026 — [communityfund.stellar.org](https://communityfund.stellar.org/submissions/recuRA0YWV9ZKYey7)
- **[SỬA known_pq]** Stellar chưa có trong known_pq.json. Nên thêm với status `live` và ghi chú phạm vi "chỉ Soroban".

**Aptos (APT): testnet/devnet, SLH-DSA-SHA2-128s (FIPS 205, hàm băm), AIP-137 được chấp nhận ~4/2026, devnet ~10/2026**
- AIP-137 thêm SLH-DSA-SHA2-128s làm loại chữ ký tùy chọn. Ed25519 vẫn mặc định. Hỗ trợ lai qua MultiKey (AIP-55) — [AIP-137](https://gregnazario.github.io/AIPs/aips/137/); [Cointelegraph 12/2025](https://cointelegraph.com/news/aptos-introduces-post-quantum-signatures-proposal)
- Được chấp nhận. Tính đến cuối 10/2026 mới chạy trên **Devnet**, chưa bật trên testnet hay mạng chính. Cần thêm một phiếu quản trị riêng để bật — [Crypto Briefing](https://cryptobriefing.com/aptos-aip-137-post-quantum-signatures/)
- Chữ ký khoảng 7.856 byte, lớn hơn Ed25519 khoảng 82 lần — [Cryptonomist](https://en.cryptonomist.ch/2025/12/19/aptos-post-quantum-slh-dsa/)
- **[SỬA known_pq]** Đổi `hash_based` thành `true` vì SLH-DSA là chữ ký hàm băm. Status có thể nâng từ "roadmap" lên "testnet" (đang ở devnet).

**Sui: roadmap (két dự kiến lên mạng chính cuối 2026; tài khoản testnet cuối 2026 rồi mạng chính Q1/2027), ML-DSA-65 + SLH-DSA-SHA2-128s, công bố 8/2026**
- ML-DSA-65 (FIPS 204) sẽ là chữ ký gốc của giao thức cho tài khoản thường. SLH-DSA-SHA2-128s (FIPS 205) chạy trong hợp đồng Move làm két cho tài sản giá trị cao — [sui.io](https://www.sui.io/blog/making-sui-quantum-ready); [The Block 6/8/2026](https://theblock.co/news/web3/2026-08-06-sui-post-quantum-signature-scheme-410968)
- Address alias cho phép đổi khóa ủy quyền sang khóa PQ mà giữ nguyên địa chỉ. Khóa ML-DSA dẫn xuất từ cụm từ khôi phục hiện có — [Analytics Insight](https://www.analyticsinsight.net/news/sui-prepares-quantum-safe-accounts-without-new-wallet-addresses)
- Mốc thời gian: két nhắm lên mạng chính "năm nay" (2026); tài khoản ML-DSA lên testnet cuối 2026, mạng chính Q1/2027 — [The Block](https://theblock.co/news/web3/2026-08-06-sui-post-quantum-signature-scheme-410968); [Analytics Insight](https://www.analyticsinsight.net/news/sui-prepares-quantum-safe-accounts-without-new-wallet-addresses)
- Chưa tìm được xác nhận két SLH-DSA đã lên mạng chính tính đến 5/12/2026. Status "testnet" trong known_pq có lẽ hơi sớm; "roadmap" chính xác hơn cho đến khi xác minh được.

**Hedera (HBAR): roadmap, FN-DSA/Falcon (FIPS 206), di chuyển khóa người dùng dự kiến 2027**
- Blog Hedera ngày 10/4/2026: tài khoản và giao dịch vẫn dùng ECDSA secp256k1 và Ed25519, cả hai đều không chống lượng tử. Kế hoạch thêm loại khóa PQ để người dùng tự di chuyển — [hedera.com](https://hedera.com/blog/post-quantum-cryptography-and-blockchain/)
- Theo tóm tắt của bên thứ ba, lộ trình có 4 giai đoạn: (1) TLS PQ giữa các node, (2) kết nối client, (3) ký sự kiện đồng thuận lai Ed25519 + FN-DSA, (4) di chuyển khóa người dùng năm 2027 sau khi FIPS 206 hoàn tất — [Autheo](https://www.autheo.com/signals/hedera-post-quantum-cryptography-roadmap-april-2026). Trang này không tải được nên chỉ dựa trên đoạn trích tìm kiếm.
- SHA-384 và AES-256 vốn đã an toàn trước lượng tử (theo known_pq) — [hedera.com](https://hedera.com/blog/post-quantum-cryptography-and-blockchain/)
- Không tìm thấy HIP (đề xuất cải tiến Hedera) có số hiệu nào về chữ ký PQ.

**Zcash (ZEC): live nhưng chỉ là "khôi phục được trước lượng tử", KHÔNG phải chữ ký PQ. Ironwood (NU6.3) kích hoạt 28/7/2026. Mục tiêu PQ đầy đủ năm 2027**
- 5/2026: ZODL tuyên bố ví quantum-recoverable ra trong 1 tháng, PQ đầy đủ trong 12–18 tháng — [CoinDesk 8/5/2026](https://www.coindesk.com/tech/2026/05/08/zcash-to-roll-out-quantum-recoverable-wallets-within-a-month-go-quantum-proof-by-2027)
- Ironwood (NU6.3) kích hoạt ở khối 3.428.143 ngày 28/7/2026, thay pool Orchard sau một lỗi. Ghi chú Ironwood theo ZIP 2005 là định dạng "quantum-recoverable" — [The Block](https://www.theblock.co/news/ecosystems/2026-07-28-zcash-ironwood-upgrade-launching-new-shielded-pool-after-orchard-vulnerability-409934); [Ironwood spec](https://zcash.github.io/ironwood/concepts/quantum-recoverability.html)
- Ironwood **không** làm giao dịch ẩn danh kháng lượng tử ngay lúc này. Sean Bowe nói bằng chứng và chữ ký vẫn có thể bị đe dọa. Cơ chế này chỉ giúp sau này khôi phục được tiền — [Blockonomi](https://blockonomi.com/zcash-advances-quantum-readiness-with-ironwoods-shielded-notes-upgrade/); [Coin-Turk](https://en.coin-turk.com/zcash-activates-ironwood-upgrade-with-new-shielded-pool-moves-toward-quantum-fund-recovery/)
- NU7 (6/11/2026, khối 3.543.405): thời gian khối 25 giây, cơ chế NSM, bỏ pool Sprout. Không có chữ ký PQ — [The Block](https://theblock.co/news/defi/2026-11-06-zcashs-nu7-goes-live-435807)
- Zebra đã thêm "NU8" (chưa có độ cao kích hoạt) vào nhánh main ngày 4/12/2026. Chưa rõ NU8 có thành phần PQ hay không — [github.com/ZcashFoundation/zebra/commits/main](https://github.com/ZcashFoundation/zebra/commits/main)
- **[SỬA known_pq]** known_pq ghi "Dự kiến nâng cấp tháng 1/2027 thêm chữ ký hàm băm cho địa chỉ công khai". **Không tìm được nguồn nào xác nhận** điều này; nguồn CoinDesk được trích không nói vậy. Nên sửa summary thành: "Ironwood 28/7/2026: ghi chú khôi phục được trước lượng tử (ZIP 2005); chưa có chữ ký PQ; mục tiêu PQ đầy đủ 2027". Status nên là "roadmap" cho chữ ký và "live" cho khả năng khôi phục.

**Sei (SEI): roadmap/bản nháp, SIP-5 (chưa rõ thuật toán), ngày chưa xác định**
- Sei Labs đề xuất SIP-5: gắn khóa kháng lượng tử vào tài khoản hiện có, giữ nguyên địa chỉ, số dư, approvals và lịch sử. Sau một mốc cắt (nếu quản trị thông qua), tài khoản chưa nâng cấp không gửi được nhưng vẫn nhận được — [Crypto-Economy](https://crypto-economy.com/sei-labs-outlines-sip-5-to-keep-network-accounts-safe-from-future-quantum-threats/); [blog.sei.io](https://blog.sei.io/keeping-the-sei-network-safe-from-quantum-computers/) (không tải được)
- Đây vẫn là bản nháp, chưa lên mạng chính — [DailyCoin](https://dailycoin.com/sei-has-a-quantum-resistance-draft-algorands-got-receipts/)
- Theo nghiên cứu của Sei, ML-DSA ở mức 200k TPS (Giga) sẽ đẩy băng thông lên 0,48–1,57 GB/s, nên Sei tìm các lược đồ nhanh hơn — [blog.sei.io research](https://blog.sei.io/research/building-giga-what-quantum-computing-means-for-high-performance-chains/)

**IOTA: none found cho sổ cái; ML-DSA thử nghiệm chỉ trong IOTA Identity (10/2025)**
- IOTA Identity 1.7 Beta thêm chữ ký ML-DSA và chữ ký lai cho verifiable credentials, dạng "experimental". Không áp dụng cho tài khoản hay giao dịch — [blog.iota.org](https://blog.iota.org/iota-identity-1-7-beta/); [Biometric Update](https://www.biometricupdate.com/202510/iota-adds-post-quantum-cryptography-to-its-identity-framework)
- Một trang theo dõi không chính thức cho rằng mọi chữ ký chuyển tiền trên mạng chính đều có thể bị phá và IOTA chưa công bố kế hoạch khắc phục. Nguồn yếu, nhưng khớp với việc không tìm thấy lộ trình nào — [layerqu](https://layerqu.pages.dev/chains/iota/)
- Bối cảnh: IOTA Rebased (2025) dựa trên kiến trúc Move/Sui. IOTA ban đầu dùng chữ ký Winternitz (hàm băm), nhưng đã bỏ để chuyển sang Ed25519. **Chưa có URL nguồn cho chi tiết lịch sử này** (xem Gaps).

**ICP (Internet Computer): none found (chỉ mức nghiên cứu/nhận thức)**
- DFINITY trả lời trên forum rằng họ "aware of the risks" đối với các lược đồ đang dùng trong ICP, nhưng không có lộ trình kèm ngày — [forum.dfinity.org](https://forum.dfinity.org/t/quantum-resistant-encryption-on-the-road-map/47657)
- ICP dùng BLS (BLS12-381) cho hoạt động nội bộ, và chain-key ECDSA/Schnorr cho các chuỗi khác. Tất cả đều dựa trên logarit rời rạc — [docs.internetcomputer.org](https://docs.internetcomputer.org/concepts/chain-key-cryptography/); [Substack basedgiant](https://basedgiant.substack.com/p/quantum-computing-and-icp-explained)
- Trang theo dõi không chính thức ghi "no dated milestone roadmap found" — [layerqu](https://layerqu.pages.dev/chains/internet-computer/)

**Celestia (TIA): none found**
- Không tìm thấy kế hoạch PQ chính thức. Trang theo dõi không chính thức nói các nâng cấp chưa đề cập phòng thủ lượng tử. Khóa validator dùng Ed25519 và đây là nguồn xác thực cho nhiều rollup, nên rủi ro lan sang rollup — [layerqu](https://layerqu.pages.dev/chains/celestia/)

### Inferences
- Xếp hạng theo **mức đã triển khai** cho tài khoản người dùng:
  1. NEAR (gốc, mọi tài khoản, giữ địa chỉ) ≈ Algorand (gốc, Falcon-1024)
  2. CKB (hàm băm, gốc qua lock script nhưng ví hạn chế)
  3. Stellar (chỉ hợp đồng Soroban, mới tháng 11)
  4. Aptos (devnet)
  5. Sui (lộ trình gần, thiết kế tốt: lattice + hàm băm + giữ địa chỉ)
  6. Zcash (chỉ khôi phục)
  7. Hedera, Sei (lộ trình/bản nháp)
  8. IOTA, ICP, TIA (không có)
- Về "đa nền toán":
  - Sui (ML-DSA + SLH-DSA) và Aptos (SLH-DSA + Ed25519 lai qua MultiKey) có thiết kế đa nền rõ nhất.
  - CKB có thể chạy bất kỳ lock script nào nên linh hoạt mã hóa cao nhất về mặt kiến trúc.
- Trên những chuỗi đã "live", **tầng đồng thuận/validator vẫn dùng mật mã cổ điển** (NEAR, Algorand, Stellar). Nghĩa là "live" chỉ áp dụng cho tài khoản.

### Gaps
- Chưa xác nhận được bằng thông báo chính thức của SDF rằng Protocol 30 đã kích hoạt trên mạng chính (chỉ có báo chí).
- Chưa rõ két SLH-DSA của Sui đã lên mạng chính hay chưa.
- Chưa rõ Falcon-512 và multisig PQ của Algorand đã ra mắt hay chưa (mục tiêu cuối 2026).
- SIP-5 của Sei: không biết ngày công bố và thuật toán cụ thể vì blog.sei.io bị chặn.
- Mâu thuẫn về code_hash mainnet của lock script SPHINCS+ trên CKB (README ghi "not deployed", tài liệu chính thức ghi đã triển khai).
- Lịch sử IOTA chuyển từ Winternitz sang Ed25519 (Chrysalis, khoảng 2021) chưa có URL nguồn trong lượt nghiên cứu này.
- Không tìm thấy nguồn cho thông tin "chữ ký hàm băm tháng 1/2027" của Zcash trong known_pq.

---

## Câu hỏi 2: Giới hạn nguồn cung: tối đa cứng, % lưu hành, cơ chế lạm phát/giảm phát, thay đổi chính sách gần đây

### Takeaway
**Có trần cứng:** ZEC (21 triệu), ALGO (10 tỷ), SUI (10 tỷ), HBAR (50 tỷ), XLM (khoảng 50 tỷ, không lạm phát từ 2019), SEI (10 tỷ), và **APT (trần 2,1 tỷ mới thông qua 4/2026; CoinGecko có thể vẫn ghi không trần)**.

**Không có trần:**
- NEAR: lạm phát 2,5%, đang giảm dần xuống 1,6% theo HSP-029 (thông qua 11/2026).
- ICP: Mission 70 nhắm khoảng 2,9%.
- IOTA: phát hành 767k mỗi epoch, đốt phí.
- TIA: khoảng 2,5%.
- CKB: phần phát hành cơ bản có trần 33,6 tỷ, nhưng phát hành thứ cấp 1,344 tỷ/năm là vĩnh viễn.

### Cited Findings

**ZEC: trần cứng 21 triệu**
- NU7 (6/11/2026) đưa vào NSM (ZIP 235). 60% phí giao dịch bị rút khỏi lưu hành vào một quỹ dự trữ, sẽ phát hành lại làm phần thưởng khối từ khối 8.939.664 (khoảng 2031). Trần 21 triệu giữ nguyên — [Decrypt](https://decrypt.co/382692/zcashs-nu7-upgrade-goes-live-recycling-60-of-fees-to-fund-future-block-rewards); [Unchained](https://unchainedcrypto.com/zcash-activates-nu7-taking-60-of-transaction-fees-out-of-circulation/)
- Nhiều báo gọi đây là "burn" nhưng thực chất là tạm rút ra rồi phát hành lại sau — [Coinedition](https://coinedition.com/zcash-wants-to-burn-fees-and-recycle-them-into-miner-rewards/)
- Pool Sprout bị đóng, khoảng 16 triệu USD ZEC bị khóa trong đó — [Bitcoin.com](https://news.bitcoin.com/blockchain/zcash-rises-upgrade-freezes-16m-zec-security-reserve/)
- % lưu hành: chưa lấy được (xem Gaps).

**ALGO: trần cứng 10 tỷ**
- Khoảng 8,94 tỷ lưu hành (≈89%) theo dữ liệu 26/6/2026. Mở khóa khoảng 527k ALGO/ngày, dự kiến lưu hành hết 10 tỷ vào khoảng 2030 — [Coinranking](https://coinranking.com:443/coin/TpHE2IShQw-sJ+algorand-algo); [MEXC](https://www.mexc.com/price/ALGO/tokenomics)

**SUI: trần cứng 10 tỷ**
- Khoảng 4,0–4,14 tỷ lưu hành (≈40–41%). Khoảng 60% còn khóa, mở dần đến khoảng 2030 (khoảng 64 triệu SUI/tháng) — [DefiLlama](https://defillama.com/unlocks/sui-foundation); [KuCoin](https://www.kucoin.com/blog/sui-three-year-unlock-ends-inflation-pressure-eases-in-2026)
- Phần thưởng staking trả từ quỹ trợ cấp có sẵn trong 10 tỷ, không in thêm. Một bài phân tích đặt tiêu đề "No inflation, but 60% of supply still unvesting" — [DEV](https://dev.to/mrnasdog/sui-sui-no-inflation-but-60-of-supply-still-unvesting-2fmi)
- **Rủi ro pha loãng lớn nhất trong nhóm có trần.**

**APT: trần cứng 2,1 tỷ (MỚI)**
- Quỹ Aptos đề xuất ngày 19/2/2026: trần 2,1 tỷ, giảm staking từ 5,19% xuống khoảng 2,6%, tăng phí gas 10 lần, khóa vĩnh viễn 210 triệu APT vào staking. Lúc đó lưu hành 1,196 tỷ (≈57%) — [Cointelegraph](https://cointelegraph.com/news/aptos-eyes-tokenomics-update-that-will-turn-apt-deflationary); [Invezz](https://invezz.com/news/2026/02/19/aptos-plans-hard-cap-and-10x-gas-fees-to-drive-apt-deflation/)
- Đề xuất #183 thông qua gần như tuyệt đối (335,2 triệu phiếu thuận, 1.500 phiếu chống). Có hiệu lực khoảng 14/4/2026 — [KuCoin flash](https://www.kucoin.com/news/flash/aptos-implements-2-1b-apt-hard-cap-cuts-staking-rewards-and-increases-gas-fees); [KuCoin blog](https://www.kucoin.com/blog/aptos-staking-yield-drops)
- Đợt mở khóa 4 năm cho nhà đầu tư sớm kết thúc 10/2026 — [Crypto.news](https://crypto.news/aptos-foundation-proposes-supply-cap-and-reduced-staking-rewards-in-deflation-push/)
- **Chỉ có nguồn KuCoin cho việc thông qua.** Cần kiểm tra trên governance.aptosfoundation.org. CoinGecko có thể vẫn ghi `max_supply` = null.

**HBAR: trần cứng 50 tỷ (đúc sẵn toàn bộ, không phát hành mới)**
- Khoảng 43,37 tỷ lưu hành (≈86,6%) theo một trang tổng hợp. Hedera không tự định nghĩa "lưu hành", chỉ công bố lượng "đã phát hành" — [MEXC](https://www.mexc.com/price/HBAR/tokenomics); [Cryptonews](https://cryptonews.net/news/analytics/33189947/); [Hedera treasury blog](https://hedera.com/blog/introducing-the-hedera-treasury-management-report/)
- Dự báo kho bạc Q3/2026: phát hành 4,07 tỷ. Nếu hoàn tất, chỉ còn khoảng 2,4 tỷ chưa phát hành. Các dự báo trước thường cao hơn thực tế (Q2 dự báo 4 tỷ nhưng thực tế chỉ 186 triệu) — [DailyCoin](https://dailycoin.com/268-million-hbar-release-raises-fresh-supply-questions/)
- Phí không bị đốt mà chia cho staking, node và kho bạc — [DailyCoin](https://dailycoin.com/268-million-hbar-release-raises-fresh-supply-questions/)

**XLM: trần cố định khoảng 50,0 tỷ, không lạm phát giao thức**
- Cơ chế lạm phát bị gỡ năm 2019 — [DEV](https://dev.to/mrnasdog/stellar-xlm-inflation-analysis-zero-protocol-mint-sdf-deploys-are-the-only-flow-180g); [developers.stellar.org](https://developers.stellar.org/docs/glossary/lumen-supply/)
- Lưu hành 35,02 tỷ (≈70%) tại 30/9/2026. SDF còn giữ khoảng 14,7 tỷ — [Blockworks Q3/2026](https://blockworks.com/api/investor-report/stellar-token-holder-report-q3-2026/pdf)
- Nguồn cung mới duy nhất là SDF phân phối dần số đang nắm giữ.

**SEI: trần 10 tỷ**
- Module mint phát hành theo lịch giảm dần, ví dụ 180 triệu cho năm tính đến 14/8/2026, sau đó 165 triệu. Theo một bài blog, việc phát hành kết thúc năm 2033 đúng ở mức trần; MEXC lại ghi mở khóa hết vào 8/2031 (mâu thuẫn) — [DEV](https://dev.to/mrnasdog/sei-inflation-analysis-july-2026-supply-growing-on-every-front-nothing-takes-it-back-4f19); [MEXC](https://www.mexc.com/price/SEI/tokenomics)
- Mở khóa khoảng 113 triệu/tháng, chủ yếu cho đội ngũ và quỹ — [MEXC](https://www.mexc.com/price/SEI/tokenomics)
- Trần 10 tỷ được công bố theo Foresight News — [Binance Square](https://www.binance.com/en/square/post/968983)
- % lưu hành chưa có số đáng tin.

**NEAR: KHÔNG có trần**
- Lạm phát giảm từ 5% xuống 2,5% ngày 30/10/2025. Phiếu cộng đồng ban đầu không đạt ngưỡng 66,67%, nhưng đội lõi vẫn đưa vào bản nâng cấp và bị chỉ trích — [The Defiant](https://thedefiant.io/news/blockchains/near-protocol-halving-upgrade-community-vote); [Blockworks](https://blockworks.co/news/near-inflation-reduction-vote)
- HSP-029 (House of Stake) giảm mức phát hành tối đa hằng năm từ 2,5% xuống 1,6% trong 24 tháng. Được phê chuẩn ngày 16/11/2026 khi hết hạn phủ quyết của Security Council — [The Block 3/11/2026](https://www.theblock.co/news/defi/2026-11-03-near-governance-approves-token-issuance-432378); [Coinranking](https://coinranking.com/news/near-ratifies-hsp-029-inflation-cut-lowering-maximum-issuance-1-6)

**CKB: trần một phần**
- Phát hành cơ bản tổng 33,6 tỷ, giảm một nửa mỗi khoảng 4 năm. Lần giảm đầu ngày 19/11/2023 — [docs.nervos.org](https://docs.nervos.org/docs/mining/halving)
- Phát hành thứ cấp 1,344 tỷ/năm, **vô thời hạn**, chia cho thợ đào, người gửi Nervos DAO và kho bạc (phần kho bạc bị đốt) — [nervos.org knowledge base](https://www.nervos.org/knowledge-base/surprisingly_secondary_issuance_is_not_inflationary); [docs.nervos.org economics](https://docs.nervos.org/docs/concepts/economics)
- Người gửi vào Nervos DAO được bù lạm phát thứ cấp; người không gửi thì bị pha loãng.
- Một số nguồn thứ cấp ghi sai rằng 33,6 tỷ là "mỗi năm" — [OKX](https://www.okx.com/learn/what-is-nervos-network-ckb-tokenomics-ecosystem)

**ICP: KHÔNG có trần**
- Mission 70 nhắm giảm lạm phát ít nhất 70% vào cuối 2026, từ 9,72% xuống 2,92%. Phía cung giảm thưởng bỏ phiếu (5,88% → 3,45%) và thưởng node (3,84% → 1,97%). Phần còn lại cần đốt cycles tăng khoảng 15 lần — [Mission 70 whitepaper](https://internetcomputer.org/whitepapers/mission70.pdf); [forum.dfinity.org](https://forum.dfinity.org/t/mission-70-is-now-here/62587)
- NNS thông qua khoảng 3–4/2026 (các nguồn ghi ngày khác nhau) — [BeInCrypto](https://beincrypto.com/internet-computer-icp-mission70-inflation-reduction)
- Một phân tích phản biện cho biết trong 12 tháng đến 10/2026, lượng đốt dưới 0,7 triệu ICP trong khi in mới khoảng 19,4 triệu — [forum.dfinity.org](https://forum.dfinity.org/t/icp-s-mission-70-a-candid-and-detailed-analysis/65400); [DEV](https://dev.to/mrnasdog/icp-inflation-analysis-july-2026-supply-growing-but-the-mint-is-easing-3f8)

**IOTA: KHÔNG có trần (Rebased)**
- 4,6 tỷ chuyển từ Stardust. Giao thức in 767.000 IOTA mỗi epoch (khoảng mỗi ngày); phí bị đốt — [docs.iota.org](https://docs.iota.org/about-iota/tokenomics/iota-token)
- Lạm phát ban đầu khoảng 6%/năm — [Coinpaprika](https://coinpaprika.com/education/iota-cryptocurrency-tangle-rebased-and-iot-payments/)
- Với lượng giao dịch thấp, phần đốt không đáng kể — [DEV 6/2026](https://dev.to/mrnasdog/iota-inflation-analysis-june-2026-supply-growing-with-nothing-to-take-it-back-3mhl)
- **Thay đổi chính sách lớn:** trước Rebased, IOTA có nguồn cung cố định. CoinGecko có thể vẫn hiển thị max ~4,6 tỷ cũ.

**TIA: KHÔNG có trần**
- Sau nâng cấp v6 (CIP-41), lạm phát giảm xuống khoảng 2,5% vào 11/2025 — [CIP-41](https://cips.celestia.org/cip-041.html)
- Phát hành khoảng 1,81 triệu TIA/tuần. Không còn đợt mở khóa lớn nào được lên lịch tính đến 2/12/2026 — [DefiLlama](https://defillama.com/unlocks/celestia)
- Đề xuất "Proof of Governance" (giảm phát hành xuống ~0,25%) và "Sustainable Blob Economy" (9/2026) **chưa được thông qua** — [BeInCrypto](https://beincrypto.com/celestia-upgrade-and-proof-of-governance-a-turning-point-for-tia); [Cryptopolitan](https://www.cryptopolitan.com/celestias-tia-rebounds-blob-economy-plan/)

### Inferences
- Theo tiêu chí "nguồn cung có giới hạn như Bitcoin":
  - Khớp nhất: ZEC (21 triệu, PoW, halving).
  - Tiếp theo: XLM (cố định, không lạm phát) và HBAR (cố định, ~87% đã lưu hành).
  - ALGO (~89%) cũng khớp.
  - SUI và APT có trần nhưng lượng lưu hành còn thấp (40% và ~57%), nên rủi ro pha loãng cao.
  - SEI có trần nhưng phát hành kéo dài đến 2031–2033.
- **Không đạt tiêu chí 2:** NEAR, ICP, IOTA, TIA. CKB đạt một phần (lạm phát thứ cấp vĩnh viễn, nhưng chủ yếu "đánh thuế" người không gửi vào DAO).
- **Rủi ro dữ liệu CoinGecko cũ:**
  - APT: trần 2,1 tỷ mới.
  - IOTA: chuyển từ cố định sang lạm phát.
  - NEAR: lạm phát 1,6% mới.
  - ZEC: NSM.
  - Nên ghi đè thủ công trong pipeline (s3/s5).

### Gaps
- Không lấy được số lưu hành hiện tại (12/2026) cho cả 12 coin vì api.coingecko.com bị chặn. Thiếu hẳn số cho ZEC, NEAR, ICP, IOTA, TIA, SEI, CKB. Pipeline `s3` sẽ lấy được khi chạy thật.
- Việc APT thông qua trần 2,1 tỷ chỉ có nguồn KuCoin.
- Tỷ lệ đốt phí của NEAR (70% phí bị đốt) chưa được xác minh lại trong lượt nghiên cứu này.

---

## Câu hỏi 3: Hoạt động GitHub (commit sau ~2026-09-06)

### Takeaway
**Cả 12 dự án đều đang hoạt động mạnh.** Kho chính của mỗi dự án đều có commit trong vòng 1–3 ngày trước 2026-12-05.

### Cited Findings
(Đọc trang commits trên github.com bằng WebFetch ngày 2026-12-05)
- NEAR: `near/nearcore` (master), commit mới nhất 4/12/2026 ("feat(network): reserve tier3 requester connections…") — [GitHub](https://github.com/near/nearcore/commits/master)
- CKB: `nervosnetwork/ckb` (develop), 3/12/2026 ("fix(cli): parse assume-valid targets…") — [GitHub](https://github.com/nervosnetwork/ckb/commits/develop)
- ALGO: `algorand/go-algorand` (master), 4/12/2026 — [GitHub](https://github.com/algorand/go-algorand/commits/master)
- SUI: `MystenLabs/sui` (main), 4/12/2026 — [GitHub](https://github.com/MystenLabs/sui/commits/main)
- APT: `aptos-labs/aptos-core` (main), 5/12/2026 — [GitHub](https://github.com/aptos-labs/aptos-core/commits/main)
- HBAR: `hiero-ledger/hiero-consensus-node` (main), 5/12/2026. Mã node của Hedera đã chuyển sang tổ chức Hiero (Linux Foundation) — [GitHub](https://github.com/hiero-ledger/hiero-consensus-node/commits/main)
- ZEC: `ZcashFoundation/zebra` (main), 4/12/2026 ("feat!: add the NU8 network upgrade…") — [GitHub](https://github.com/ZcashFoundation/zebra/commits/main)
- XLM: `stellar/stellar-core` (master), 4/12/2026 — [GitHub](https://github.com/stellar/stellar-core/commits/master)
- IOTA: `iotaledger/iota` (develop), 4/12/2026 — [GitHub](https://github.com/iotaledger/iota/commits/develop)
- ICP: `dfinity/ic` (master), 4/12/2026 — [GitHub](https://github.com/dfinity/ic/commits/master)
- SEI: `sei-protocol/sei-chain` (main), 4/12/2026 — [GitHub](https://github.com/sei-protocol/sei-chain/commits/main)
- TIA: `celestiaorg/celestia-app` (main), 4/12/2026 — [GitHub](https://github.com/celestiaorg/celestia-app/commits/main)

### Inferences
- Tiêu chí 3 không phân biệt được 12 coin này. Tất cả đều đạt rõ ràng.
- **Lưu ý cho pipeline `s4`:** nếu tìm repo theo tên coin thì Hedera nên trỏ tới tổ chức `hiero-ledger` chứ không phải `hashgraph`. Với Zcash, `zcash/zcash` (zcashd) đang được thay bằng Zebra, nên dùng `ZcashFoundation/zebra` hoặc `zcash/librustzcash`.

### Gaps
- Không kiểm tra được `zcash/zcash` (chỉ kiểm tra zebra). Dùng curl/API của GitHub bị chặn (403); chỉ đọc được bằng WebFetch.

---

## Câu hỏi 4: Còn giao dịch spot trên Binance không? Rủi ro và lưu ý

### Takeaway
Không tìm thấy thông báo hủy niêm yết hay gắn Monitoring Tag nào trong 2026 cho 12 coin này. Tag của ZEC đã được gỡ ngày 9/7/2025. Tuy vậy, **chưa xác minh trực tiếp được trạng thái TRADING** vì api.binance.com bị chặn.

### Cited Findings
- Binance gắn Monitoring Tag cho ZEC (và XMR) từ 1/2024, rồi **gỡ ngày 9/7/2025** sau đợt rà soát định kỳ — [Coinedition](https://coinedition.com/binance-removes-monitoring-seed-tags-zec-altcoins/); [U.Today](https://u.today/binance-u-turn-popular-crypto-asset-saved-from-delisting-risk)
- Các đợt gắn tag và hủy niêm yết tháng 4/2026 (FARM, HIGH, MLN, RESOLV, SYS, TRU, VELODROME; hủy niêm yết BIFI, FIO, FUN, MDT, OXT, WAN) không có coin nào trong nhóm này — [BeInCrypto](https://beincrypto.com/binance-monitoring-tag-seven-tokens-delisting/)
- Rủi ro riêng của ZEC: là coin riêng tư nên chịu áp lực pháp lý. Đó là lý do bị gắn tag năm 2024 — [The Block](https://www.theblock.co/post/270282/binance-monitoring-tag-monero-zcash)

**Tóm tắt rủi ro và lưu ý theo coin (dựa trên các nguồn ở trên):**
- **NEAR:** PQ chỉ cho tài khoản; đồng thuận đến 2027. Chữ ký lớn (~3,3 KB). Lạm phát không trần. Có tiền lệ đội lõi đưa thay đổi kinh tế vào dù phiếu cộng đồng không đạt.
- **CKB:** PQ chỉ có qua một ví cộng đồng tùy chọn. Tối thiểu 73 CKB mỗi cell. Có mâu thuẫn về code_hash. Lạm phát thứ cấp vĩnh viễn.
- **ALGO:** Falcon cho tài khoản là opt-in. Falcon-512 và multisig PQ chưa xác nhận. Đồng thuận vẫn cổ điển.
- **SUI:** mới là lộ trình. Còn khoảng 60% nguồn cung chưa mở khóa.
- **APT:** PQ mới ở devnet và cần thêm phiếu quản trị. Trần 2,1 tỷ mới, có thể chưa phản ánh trên CoinGecko.
- **HBAR:** PQ chỉ là lộ trình; FN-DSA (FIPS 206) chưa thành chuẩn chính thức. Kho bạc phát hành khó dự đoán.
- **ZEC:** chỉ "khôi phục được", không phải chữ ký PQ. Tiền ở pool cũ (Sapling/Orchard) không có tính chất này. Rủi ro pháp lý của coin riêng tư.
- **XLM:** PQ chỉ dành cho tài khoản hợp đồng Soroban; Ed25519 vẫn mặc định. SDF nắm khoảng 29% nguồn cung.
- **IOTA:** sổ cái không có PQ (chỉ Identity thử nghiệm). Rebased bỏ nguồn cung cố định để chuyển sang lạm phát.
- **ICP:** không có PQ. Lạm phát cao (~5–9%); Mission 70 phụ thuộc lượng đốt.
- **SEI:** SIP-5 mới là bản nháp; chính Sei nói PQ xung đột với mục tiêu thông lượng.
- **TIA:** không có PQ, không có trần. Là lớp DA nên rủi ro lan sang rollup.

### Inferences
- Theo cả 3 tiêu chí (PQ đã triển khai, trần cứng, đang hoạt động), **ALGO** có hồ sơ tốt nhất: Falcon-1024 live, trần 10 tỷ, ~89% đã lưu hành.
- Tiếp theo:
  - **XLM**: ML-DSA trong Soroban, trần cố định, không lạm phát.
  - **CKB**: SPHINCS+ live, nhưng lạm phát thứ cấp.
  - **NEAR**: PQ tốt nhất, nhưng không trần.
- Nhóm "sắp có PQ và có trần": **SUI, APT, HBAR, ZEC**.
- IOTA, ICP, TIA không đạt tiêu chí 1 lẫn tiêu chí 2.

### Gaps
- Chưa xác minh được trạng thái TRADING trên Binance spot qua API. Pipeline `s1` khi chạy thật sẽ xác nhận.
- Không tìm thấy thông báo Binance nào tháng 11–12/2026 cho các coin này. Không thể loại trừ thông báo rất mới.

---

## Câu hỏi 5 (bổ sung phạm vi): Dự án còn "sống" thật không và cộng đồng đánh giá thế nào (2025–2026)

**Giới hạn quan trọng:** yêu cầu mở rộng phạm vi đến khi **ngân sách tìm kiếm web của lượt này đã hết** (giới hạn 200 lượt WebSearch dùng chung cho các agent). DefiLlama (api.llama.fi) và Electric Capital (developerreport.com) cũng bị chặn mạng. Vì vậy mục này **chỉ dựa trên các nguồn đã thu thập ở trên**. Hoàn toàn thiếu số dev từ Electric Capital, TVL, địa chỉ hoạt động và quy mô cộng đồng (xem Gaps). Cần một lượt nghiên cứu tiếp theo cho phần cảm nhận cộng đồng.

### Takeaway
Theo tín hiệu giao hàng, cả 12 dự án đều còn hoạt động: mỗi dự án có ít nhất một nâng cấp mạng chính hoặc một quyết định quản trị lớn trong 2025–2026, và có commit trong tuần này.

Các điểm gây tranh cãi có nguồn:
- NEAR: đội lõi áp thay đổi lạm phát dù phiếu không đạt.
- ICP: Mission 70 bị nghi ngờ về lượng đốt thực tế.
- Zcash: lỗi pool Orchard dẫn tới Ironwood.
- HBAR: dự báo phát hành kho bạc nhiều lần sai.
- IOTA và SEI: bị chỉ trích lạm phát không có lực đốt bù.
- TIA: giá giảm hơn 90% từ đỉnh.

Chưa đủ dữ liệu để chấm điểm cảm nhận cộng đồng một cách định lượng.

### Cited Findings (tín hiệu hoạt động và tranh cãi, mỗi coin 2–4 ý)

**NEAR**
- Giao hàng: bản 2.13 (chữ ký PQ) lên mạng chính 20/7/2026 — [Crypto Briefing](https://cryptobriefing.com/near-protocol-post-quantum-key-support/). HSP-029 được House of Stake phê chuẩn ngày 16/11/2026 — [Coinranking](https://coinranking.com/news/near-ratifies-hsp-029-inflation-cut-lowering-maximum-issuance-1-6). Cho thấy quản trị đang vận hành.
- Tranh cãi: năm 2025, phiếu giảm lạm phát chỉ đạt 45%, dưới ngưỡng 66,67%, nhưng đội lõi vẫn đưa vào bản nâng cấp. Một số validator chỉ trích công khai — [The Defiant](https://thedefiant.io/news/blockchains/near-protocol-halving-upgrade-community-vote); [Blockworks](https://blockworks.co/news/near-inflation-reduction-vote)
- Cảm nhận: báo chí tích cực về PQ ("first major blockchain with post-quantum key support"); quản trị gây tranh cãi → **trung tính đến tích cực**.

**CKB (Nervos)**
- Giao hàng: lock script SPHINCS+ và ví Quantum Purse (2/2026). Dự án do quỹ Spark của CKB Eco Fund tài trợ, nghĩa là quỹ hệ sinh thái vẫn chi tiền — [Chainwire](https://chainwire.org/2026/02/02/nervos-ckb-adapts-with-post-quantum-protection-via-sphincs/); [talk.nervos.org](https://talk.nervos.org/t/ckb-eco-fund-spark-program-spotlight-tea-and-his-quantum-purse/8910)
- Hạn chế: tính năng PQ phụ thuộc vào một nhà phát triển cộng đồng ("use at your own risk"); chưa có sàn hay đơn vị lưu ký lớn hỗ trợ — [qrindex](https://qrindex.pages.dev/projects/nervos-network/)
- Repo `nervosnetwork/ckb` có commit thưa hơn các dự án khác (3/12 và 24/11) — [GitHub](https://github.com/nervosnetwork/ckb/commits/develop)

**ALGO**
- Giao hàng đúng hẹn: lộ trình 6/2026 hứa tài khoản Falcon trong Q3/2026, và v5.0.0 ra ngày 16/8/2026 — [algorand.co](https://algorand.co/blog/algorand-v5.0.0-is-here.-heres-what-it-means-for-you)
- Cảm nhận báo chí tích cực về PQ, ví dụ DailyCoin: "Sei Has a Quantum Resistance Draft. Algorand's Got Receipts" — [DailyCoin](https://dailycoin.com/sei-has-a-quantum-resistance-draft-algorands-got-receipts/); [IBTimes](https://www.ibtimes.com/algorand-wants-quantum-proof-2027-three-years-before-nsa-3804327) → **tích cực về công nghệ**.

**SUI**
- Hoạt động: nhiều công bố lớn (PQ 8/2026). Repo rất sôi động (chuỗi PR "freeze-seize" ngày 4/12/2026) — [GitHub](https://github.com/MystenLabs/sui/commits/main)
- Rủi ro: còn khoảng 60% nguồn cung bị khóa, mở dần đến 2030 — [DEV](https://dev.to/mrnasdog/sui-sui-no-inflation-but-60-of-supply-still-unvesting-2fmi)
- Lưu ý: tính năng "freeze/seize" trong commit cho thấy có cơ chế đóng băng hoặc thu giữ tài sản. Có thể gây tranh cãi về phi tập trung, nhưng **chưa có nguồn phân tích**, chỉ thấy tên commit.

**APT**
- Quản trị mạnh: đề xuất #183 (trần 2,1 tỷ) thông qua gần như tuyệt đối 4/2026; AIP-137 được chấp nhận — [KuCoin](https://www.kucoin.com/news/flash/aptos-implements-2-1b-apt-hard-cap-cuts-staking-rewards-and-increases-gas-fees); [Crypto Briefing](https://cryptobriefing.com/aptos-aip-137-post-quantum-signatures/)
- Cảm nhận: thay đổi kinh tế được báo chí coi là "deflationary push". Staking giảm còn 2,6% và được bàn luận theo hai chiều: tiêu cực ngắn hạn, tích cực dài hạn — [KuCoin blog](https://www.kucoin.com/blog/aptos-staking-yield-drops) → **trung tính đến tích cực**.

**HBAR**
- Hoạt động: mã node chuyển sang Hiero (Linux Foundation) và commit hằng ngày — [GitHub](https://github.com/hiero-ledger/hiero-consensus-node/commits/main). Có lộ trình PQ 4/2026 — [hedera.com](https://hedera.com/blog/post-quantum-cryptography-and-blockchain/)
- Điểm trừ: dự báo phát hành kho bạc nhiều lần sai lệch (Q2 dự báo 4 tỷ, thực tế 186 triệu), gây lo ngại về nguồn cung — [DailyCoin](https://dailycoin.com/268-million-hbar-release-raises-fresh-supply-questions/)

**ZEC**
- Giao hàng dày: Ironwood (28/7/2026), NU7 (6/11/2026), Zebra 7.0, NU8 đã vào mã — [The Block](https://theblock.co/news/defi/2026-11-06-zcashs-nu7-goes-live-435807); [GitHub zebra](https://github.com/ZcashFoundation/zebra/commits/main)
- Cờ đỏ đã xử lý: lỗ hổng pool Orchard (lo ngại làm giả tiền) dẫn tới Ironwood — [The Block](https://www.theblock.co/news/ecosystems/2026-07-28-zcash-ironwood-upgrade-launching-new-shielded-pool-after-orchard-vulnerability-409934). Binance đã gỡ Monitoring Tag 7/2025 — [Coinedition](https://coinedition.com/binance-removes-monitoring-seed-tags-zec-altcoins/)
- Cảm nhận: báo chí theo sát; câu chuyện "quantum-proof by 2027" được chú ý — [CoinDesk](https://www.coindesk.com/tech/2026/05/08/zcash-to-roll-out-quantum-recoverable-wallets-within-a-month-go-quantum-proof-by-2027). Vẫn chịu rủi ro pháp lý của coin riêng tư.

**XLM**
- Giao hàng: Protocol 30 "Bell" theo lịch (testnet 3/11, mạng chính 23/11/2026); kế hoạch PQ ra 6/2026 — [crypto.news](https://crypto.news/stellar-protocol-30-bell-upgrade-goes-live-on-testnet-ahead-of-mainnet-vote/)
- Quỹ (SDF) còn hoạt động và đang phân phối token: lưu hành tăng 3,1% trong Q3/2026. Có báo cáo cho holder theo quý — [Blockworks Q3/2026](https://blockworks.com/api/investor-report/stellar-token-holder-report-q3-2026/pdf)

**IOTA**
- Hoạt động: Rebased lên mạng chính 2025. Repo `iotaledger/iota` có commit hằng ngày — [blog.iota.org](https://blog.iota.org/iota-2025-review/); [GitHub](https://github.com/iotaledger/iota/commits/develop)
- Điểm trừ: phân tích độc lập (6/2026) cho rằng lạm phát lấn át, lượng đốt gần như bằng 0 do ít giao dịch. Đây là chỉ báo gián tiếp cho thấy mức sử dụng thấp — [DEV](https://dev.to/mrnasdog/iota-inflation-analysis-june-2026-supply-growing-with-nothing-to-take-it-back-3mhl). Không có lộ trình PQ cho sổ cái, dù IOTA từng nổi tiếng về chữ ký hàm băm.

**ICP**
- Hoạt động: DFINITY vẫn vận hành; Mission 70 thông qua 2026; repo `dfinity/ic` commit hằng ngày — [forum.dfinity.org](https://forum.dfinity.org/t/mission-70-is-now-here/62587); [GitHub](https://github.com/dfinity/ic/commits/master)
- Tranh cãi: phân tích phản biện cho thấy trong 12 tháng đến 10/2026, lượng đốt dưới 0,7 triệu ICP so với khoảng 19,4 triệu in mới. Mission 70 cũng đề xuất tăng chi phí tính toán 5 lần — [forum.dfinity.org](https://forum.dfinity.org/t/icp-s-mission-70-a-candid-and-detailed-analysis/65400); [Gate](https://www.gate.com/news/detail/18645731) → **cảm nhận lẫn lộn**.

**SEI**
- Hoạt động: đang xây Giga/Autobahn (commit "Autobahn BlockDB" ngày 4/12/2026) — [GitHub](https://github.com/sei-protocol/sei-chain/commits/main)
- Điểm trừ: PQ mới là bản nháp; báo chí so sánh bất lợi với Algorand — [DailyCoin](https://dailycoin.com/sei-has-a-quantum-resistance-draft-algorands-got-receipts/). Phân tích độc lập (7/2026) nói nguồn cung "growing on every front, nothing takes it back" — [DEV](https://dev.to/mrnasdog/sei-inflation-analysis-july-2026-supply-growing-on-every-front-nothing-takes-it-back-4f19)

**TIA**
- Hoạt động: nâng cấp v6 (CIP-41) 11/2025; module mới `x/fibre`, có commit 3/12/2026 — [CIP-41](https://cips.celestia.org/cip-041.html); [GitHub](https://github.com/celestiaorg/celestia-app/commits/main)
- Cảm nhận tiêu cực về giá: The Block đưa tin token giảm hơn 90% từ đỉnh; đồng sáng lập nhấn mạnh quỹ 100 triệu USD và đủ tiền hoạt động 6 năm — [The Block](https://www.theblock.co/amp/post/359387/celestia-co-founder-cites-100-million-war-chest-and-six-year-runway-to-play-the-long-game-as-native-token-drops-over-90-from-peak). Cộng đồng đang tranh luận lại mô hình kinh tế (Proof of Governance, Blob Economy) — [Cryptopolitan](https://www.cryptopolitan.com/celestias-tia-rebounds-blob-economy-plan/)

### Inferences
- Theo "giao hàng đúng lộ trình 2026":
  - Mạnh nhất: ALGO (Falcon đúng Q3), ZEC (Ironwood + NU7), XLM (Protocol 30 đúng lịch), NEAR (PQ + HSP-029).
  - Đang chờ: SUI, APT, HBAR, SEI (hứa hẹn chưa giao).
- Cờ đỏ về kinh tế và quản trị có nguồn: ICP (mục tiêu đốt chưa đạt), IOTA/SEI (lạm phát không bù), TIA (giá giảm mạnh, mô hình kinh tế đang xem lại), NEAR (quản trị bị bỏ qua 2025), HBAR (dự báo kho bạc sai).
- Không thấy bằng chứng về đội ngũ rời đi hay lộ trình bị bỏ dở cho coin nào. Lưu ý: đây có thể là do **chưa tìm**, không phải là đã xác nhận không có.

### Gaps
- **Thiếu hoàn toàn** số dev của Electric Capital, TVL, địa chỉ hoạt động, số giao dịch và quy mô cộng đồng (Twitter/Discord) của cả 12 coin. Lý do: hết ngân sách tìm kiếm và developerreport.com, api.llama.fi bị chặn. Cần lượt nghiên cứu tiếp theo.
- Chưa tìm riêng tin đội ngũ rời đi hay sa thải ở các quỹ (IOTA Foundation, DFINITY, Celestia Labs, Sei Labs, Nervos).
- Chưa có nguồn phân tích về tính năng freeze/seize của Sui.
- Đánh giá "tích cực / lẫn lộn / tiêu cực" ở trên chỉ dựa trên 1–2 bài báo mỗi coin, chưa phải khảo sát cảm nhận có hệ thống.
