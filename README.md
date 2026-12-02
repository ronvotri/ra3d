# RO 3DS Việt hóa — Votri Valley

Công cụ và bản dịch riêng cho bộ RO 3DS 0.128 do người dùng cung cấp. Tác giả game chỉ chia sẻ binary, không có mã nguồn engine. Repository không chứa game hoặc tài nguyên của tác giả.

Đang làm: đóng CIA để mở từ HOME và Việt hóa có dấu. CIA gốc đã boot tới menu trong Azahar 2126.2. Prototype dịch 10 chuỗi/18 tham chiếu đã boot; font riêng DejaVu Sans Bold sửa lỗi thiếu chữ ơ. Đây chưa phải bản Việt hóa đầy đủ và chưa kiểm máy thật.

## Cách giữ bản dịch qua update

`localization/vi.json` tách khỏi chương trình. ID là SHA256 của nguyên chuỗi nguồn UTF-8, không phải offset. Công cụ đọc 3DSX mới, giữ các bản dịch còn khớp, xuất báo cáo mục mới/mất để kiểm lại. Chưa hứa tương thích tự động với mọi phiên bản: các thay đổi mã máy/font khác fingerprint sẽ dừng, cần thích nghi rồi build/test lại.

Chuỗi dài được đặt sau vùng BSS gốc đã materialize thành zero; chỉ các mục relocation thật được đổi địa chỉ. Không tìm/thay mù trong instruction, không sửa gói content. Font riêng nạp vào linear memory cho GPU; không đổi font hệ thống/NAND.

Các module đã có: `tools/ro3ds_binary.py`, `tools/font_patch.py`, `tools/simplify_cfnt.py`, `tools/catalog_update.py`. `python -m unittest discover -s tests -v` kiểm các bất biến relocation/BSS/placeholder/asset. Script build và hướng dẫn người chơi đang bổ sung. Dữ liệu trích chuỗi/binary/private QA chỉ lưu cục bộ.

**Việt hóa bởi Votri Valley**. RO 3DS, Ragnarok và các tài nguyên gốc thuộc các tác giả/chủ sở hữu tương ứng. Đây là bộ công cụ/bản dịch không chính thức.
