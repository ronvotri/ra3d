# Nguồn công cụ

- RO 3DS 0.128 / 0.129.1 / 0.135: binary private do người dùng cung cấp. Không có mã nguồn engine; không gán giấy phép nguồn mở cho chương trình/tài nguyên game.
- devkitPro 3dstools, nhánh cxi-stuff, commit 26a73b75d37db9c5be2e6ea172ddfc0c6f278bea: https://github.com/devkitPro/3dstools/tree/cxi-stuff . Build cxitool từ nguồn; bản build cục bộ sửa memset ExHeader để zero toàn struct. Không phân phối lại nguồn/nhị phân công cụ trong repository này.
- libctru 2.7.0 trong image puebloctr-build của dự án RE4 hiện có, dùng object font.o/linear.o làm fingerprint: https://github.com/devkitPro/libctru . Không đưa object vào Git.
- makerom 0.19.0: https://github.com/3DSGuy/Project_CTR . bannertool 1.2.3: https://github.com/carstene1ns/3ds-bannertool . Dùng build từ nguồn đã có cục bộ.
- DejaVu Sans Bold: Bitstream Vera license / public-domain DejaVu changes; giấy phép giữ trong licenses/DejaVu-fonts.txt. CFNT được sinh cục bộ bằng mkbcfnt; không dùng font hệ thống bị sửa.
- Azahar 2126.2 được dùng kiểm thử giả lập; không thay cho kiểm New 3DS thật: https://github.com/azahar-emu/azahar .

## Bản Windows đóng kèm

Cxitool chứa BLZ của CUE (GPL-3.0-or-later), PolarSSL (GPL-2.0-or-later), libyaml (MIT). Gói Windows kèm toàn bộ nguồn 3dstools đúng commit trên, script build và ghi chú bản sửa memset; các thông báo bản quyền trong nguồn được giữ nguyên. Giấy phép GPL và libyaml nằm trong `licenses`. Fingerprint libctru lấy từ 2.7.0, giấy phép zlib trong `licenses/libctru.txt`. Makerom Windows lấy từ release chính thức 0.19.0, giấy phép MIT trong `licenses/makerom.txt`; không tự nhận là công cụ do Votri Valley viết.

Python 3.12.10 embedded Windows 64-bit lấy từ python.org; giữ LICENSE.txt của runtime trong gói.

## Hỗ trợ dịch cục bộ

VV-0.1 từng có 6.953 mục nháp VinAI chạy cục bộ. VV-0.2 đã đối chiếu nguồn và biên tập bằng Codex; chưa có nghiệm thu của người dịch. Mô hình `vinai/vinai-translate-en2vi-v2`, revision `82f8c91bd22e82085186b45a8a76373f5a79f667`, AGPL-3.0; không phân phối trọng số. Ghi công Nguyen và cộng sự, *A Vietnamese-English Neural Machine Translation System*, INTERSPEECH 2022. Nguồn: https://github.com/VinAIResearch/VinAI_Translate và https://huggingface.co/vinai/vinai-translate-en2vi-v2 .

Chuỗi Tây Ban Nha dùng bước trung gian Helsinki-NLP/opus-mt-es-en revision `c96e2c5399ebfae4fc43d9669556b9afa74bb69d` (Apache-2.0), chỉ suy luận cục bộ, không kèm mô hình: https://huggingface.co/Helsinki-NLP/opus-mt-es-en . VV-0.2 có 446 mục ghi công Votri Valley và 8.576 mục ghi công Votri Valley / Codex editorial. Các số trên là số mục catalog, không phải chứng nhận mọi màn hình đã dịch/kiểm thử.
