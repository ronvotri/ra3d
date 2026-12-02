# Nguồn công cụ

- RO 3DS 0.128: binary private do người dùng cung cấp. Không có mã nguồn engine; không gán giấy phép nguồn mở cho chương trình/tài nguyên game.
- devkitPro 3dstools, nhánh cxi-stuff, commit 26a73b75d37db9c5be2e6ea172ddfc0c6f278bea: https://github.com/devkitPro/3dstools/tree/cxi-stuff . Build cxitool từ nguồn; bản build cục bộ sửa memset ExHeader để zero toàn struct. Không phân phối lại nguồn/nhị phân công cụ trong repository này.
- libctru 2.7.0 trong image puebloctr-build của dự án RE4 hiện có, dùng object font.o/linear.o làm fingerprint: https://github.com/devkitPro/libctru . Không đưa object vào Git.
- makerom 0.19.0: https://github.com/3DSGuy/Project_CTR . bannertool 1.2.3: https://github.com/carstene1ns/3ds-bannertool . Dùng build từ nguồn đã có cục bộ.
- DejaVu Sans Bold: Bitstream Vera license / public-domain DejaVu changes; giấy phép giữ trong licenses/DejaVu-fonts.txt. CFNT được sinh cục bộ bằng mkbcfnt; không dùng font hệ thống bị sửa.
- Azahar 2126.2 được dùng kiểm thử giả lập; không thay cho kiểm New 3DS thật: https://github.com/azahar-emu/azahar .
