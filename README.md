# RO 3DS Việt hóa — Votri Valley

Bộ CIA và công cụ áp Việt hóa cho RO 3DS 0.128 do người dùng cung cấp. Tác giả chỉ chia sẻ binary; repository không có mã nguồn engine, game hoặc gói content.

VV-0.1 là bản thử nghiệm: catalog 7.428 mục, 7.426 chuỗi thay đổi và 12.440 tham chiếu được chuyển hướng. Có 475 mục chỉnh thủ công và 6.953 mục nháp VinAI chưa rà. Không nhận là bản Việt hóa hoàn chỉnh hoặc đã kiểm máy thật.

## Cài và build

Hướng dẫn người chơi: docs/HUONG-DAN.txt. Bộ Windows offline có Python, cxitool và makerom: bỏ bản gốc ro3ds.3dsx vào GOC rồi chạy AP-VIET-HOA.cmd. Đầu ra là thư mục CHEP_VAO_THE...; giữ đủ 32 gói content gốc và save cũ. FBI cài CIA, HOME mở game.

Dành cho phát triển: `python tools/build_cia.py original.3dsx --output <fresh-folder> --tools <native-tools-folder>`. Chạy `python -m unittest discover -s tests -v` để kiểm relocation, BSS, placeholder và số liệu. Gói Windows được dựng bằng tools/package_windows.py; công cụ nguồn có ghi công trong THIRD-PARTY.md.

## Giữ bản dịch qua update

Catalog localization/vi.json dùng ID SHA256 của chuỗi UTF-8 gốc, không dùng offset. tools/catalog_update.py đối chiếu bản game mới và xuất báo cáo cục bộ các mục giữ/mới/mất, không ghi đè catalog. Báo cáo chứa chuỗi gốc nên không đưa lên Git.

Builder mặc định chỉ nhận SHA256 của 0.128 đã kiểm. Bản game mới hoặc font/mã máy khác fingerprint cần thích nghi và test lại trước khi dùng --accept-reviewed-update. Chép đè file mới của tác giả không tự giữ Việt hóa. Title ID cố định 000400000F565700 và thư mục dữ liệu /3ds/ro3ds được giữ qua các build của dự án này; không chứa save/settings trong gói cập nhật.

Chuỗi UTF-8 được đặt sau BSS gốc, chỉ thay relocation thật; giữ ROMFS nhúng và 32 gói content. Font DejaVu riêng nạp vào linear memory, không đổi font hệ thống/NAND. Không cam kết mọi update của tác giả giữ binary tương thích.

**Việt hóa bởi Votri Valley**. Ragnarok và game/tài nguyên gốc thuộc các tác giả/chủ sở hữu tương ứng. Dự án không chính thức. Xem metadata/validation-vv01.json để biết giới hạn kiểm thử.
