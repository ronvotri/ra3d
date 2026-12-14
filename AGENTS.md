# RO 3DS Việt hóa — Votri Valley

- Repository do người dùng chỉ định: ronvotri/ra3d. Chỉ đẩy công cụ tự viết, bản dịch và metadata; không đưa game, CIA/CXI/3DSX, ROMFS, save hoặc dump chuỗi gốc vào Git.
- Nguồn game hiện tại là bộ private 0.135 chỉ có binary, tác giả không cung cấp mã nguồn. Không nhận là đã có native engine build hoặc Việt hóa giữ nguyên với mọi update.
- Theo yêu cầu cập nhật/dọn ngày 04/12/2026, 3ds ở thư mục chính là bộ chơi Việt hóa hiện hành. Các binary nguyên bản 0.128, 0.129.1 và 0.135 được lưu bất biến tại work/source-originals; 32 gói content của bản hiện hành được giữ tại 3ds/ro3ds/content. Công cụ đọc binary trong archive và tạo đầu ra riêng; không sửa save/settings/content.
- Dùng catalog UTF-8 NFC có ID SHA256 của nguyên chuỗi nguồn, không lấy offset làm ID. Các update giữ bản dịch còn khớp, báo mới/mất/đổi để kiểm lại. Không tự dịch tên file, ID protocol hoặc placeholder.
- CIA dùng Title ID 000400000F565700; dữ liệu/save gốc tại /3ds/ro3ds. Giữ ID/path khi cập nhật. Chưa có chứng nhận không trùng mọi homebrew.
- Phải kiểm placeholder, relocation, nguyên ROMFS và cài/boot emulator trước khi phát hành. Phân biệt kiểm cấu trúc, giả lập và máy thật. Không nhận full/test máy thật khi chưa có bằng chứng.
- Ghi công “Việt hóa bởi Votri Valley”. Hướng dẫn người chơi ngắn gọn TXT. Giữ log và SHA theo từng build.
