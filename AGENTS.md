# RO 3DS Việt hóa — Votri Valley

- Repository do người dùng chỉ định: ronvotri/ra3d. Chỉ đẩy công cụ tự viết, bản dịch và metadata; không đưa game, CIA/CXI/3DSX, ROMFS, save hoặc dump chuỗi gốc vào Git.
- Nguồn game hiện tại là bộ private 0.128 chỉ có binary, tác giả không cung cấp mã nguồn. Không nhận là đã có native engine build hoặc Việt hóa giữ nguyên với mọi update.
- Giữ nguyên bộ gốc E:/ROM/3DS/Ragnarok O/3ds. Công cụ luôn đọc nguồn và tạo kết quả riêng, không sửa save/settings/content gốc.
- Dùng catalog UTF-8 NFC có ID SHA256 của nguyên chuỗi nguồn, không lấy offset làm ID. Các update giữ bản dịch còn khớp, báo mới/mất/đổi để kiểm lại. Không tự dịch tên file, ID protocol hoặc placeholder.
- CIA dùng Title ID 000400000F565700; dữ liệu/save gốc tại /3ds/ro3ds. Giữ ID/path khi cập nhật. Chưa có chứng nhận không trùng mọi homebrew.
- Phải kiểm placeholder, relocation, nguyên ROMFS và cài/boot emulator trước khi phát hành. Phân biệt kiểm cấu trúc, giả lập và máy thật. Không nhận full/test máy thật khi chưa có bằng chứng.
- Ghi công “Việt hóa bởi Votri Valley”. Hướng dẫn người chơi ngắn gọn TXT. Giữ log và SHA theo từng build.
