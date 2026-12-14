# RO 3DS Việt hóa — Votri Valley

Bộ CIA và công cụ áp Việt hóa cho RO 3DS 0.135 do người dùng cung cấp. Tác giả chỉ chia sẻ binary; repository không có mã nguồn engine, game hoặc gói content.

VV-0.5 bổ sung 6.146 mục. Bảng ngôn ngữ đã đủ 5.931 cặp và có 5.514 mục rời. Đã rà kỹ năng, vật phẩm, câu hỏi và hội thoại. Có 2.303 mục mới dùng dịch máy qua kiểm tra tự động. Chưa duyệt tay mọi câu hoặc thử hết khung thoại. Đã kiểm cài đè và khởi động trên Azahar, chưa thử máy thật.

Nếu đã có 0.135 VV-0.4, giữ lại content và save, thay 3DSX rồi cài đè CIA. Từ 0.129.1 cần thay cả content.

## Cài và build

Hướng dẫn người chơi: docs/HUONG-DAN.txt. Bộ Windows offline có Python, cxitool và makerom: bỏ bản gốc ro3ds.3dsx vào GOC rồi chạy AP-VIET-HOA.cmd. Đầu ra là thư mục CHEP_VAO_THE...; dùng đủ 32 gói content gốc 0.135 và save cũ. FBI cài CIA, HOME mở game.

Dành cho phát triển: `python tools/build_cia.py original.3dsx --output <fresh-folder> --tools <native-tools-folder>`. Chạy `python -m unittest discover -s tests -v` để kiểm relocation, BSS, placeholder và số liệu. Gói Windows được dựng bằng tools/package_windows.py; công cụ nguồn có ghi công trong THIRD-PARTY.md.

## Giữ bản dịch qua update

Catalog localization/vi.json dùng ID SHA256 của chuỗi UTF-8 gốc, không dùng offset. tools/catalog_update.py đối chiếu bản game mới và xuất báo cáo cục bộ các mục giữ/mới/mất, không ghi đè catalog. Báo cáo chứa chuỗi gốc nên không đưa lên Git.

Builder mặc định chỉ nhận SHA256 của 0.135 đã kiểm. Bản game mới hoặc font/mã máy khác fingerprint cần thích nghi và test lại trước khi dùng --accept-reviewed-update. Chép đè file mới của tác giả không tự giữ Việt hóa. Title ID cố định 000400000F565700 và thư mục dữ liệu /3ds/ro3ds được giữ qua các build của dự án này; không chứa save/settings trong gói cập nhật.

Chuỗi UTF-8 được đặt sau BSS gốc, chỉ thay relocation thật; giữ ROMFS nhúng và 32 gói content. Font DejaVu riêng nạp vào linear memory, không đổi font hệ thống/NAND. Không cam kết mọi update của tác giả giữ binary tương thích.

**Việt hóa bởi Votri Valley**. Ragnarok và game/tài nguyên gốc thuộc các tác giả/chủ sở hữu tương ứng. Dự án không chính thức. Xem metadata/validation-vv05.json để biết giới hạn kiểm thử.

Bộ chơi hiện hành nằm tại ../3ds và ../cia. Binary gốc được giữ riêng tại ../work/source-originals; chỉ giữ content bản hiện hành. Xem docs/LOG-CAP-NHAT.txt cho log 0.135.
