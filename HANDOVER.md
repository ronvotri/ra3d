# VV-0.2 editorial delivery — 2026-12-03

Catalog: 9,022 entries; 8,991 changed strings and 15,078 redirected references. All prior MT entries were compared to source by Codex, edited and terminology-normalized. No machine draft markers remain. This is assisted editorial review, not human acceptance or full gameplay validation.

10 binary tests, full source/catalog/printf/numeric/NFC/protected-ID checks, CFNT coverage, original binary and all 32 content hashes passed. Offline embedded Python builder reproduces the release CXI and 3DSX. Final CIA installed in a separate Azahar 2126.2 profile and installed content exactly matches CXI. Final application started via emulator CLI; a prior VV0.2 candidate was visually checked in menu, copied Ron save, training entrance, inventory and skill list. Short sidebar/tab labels were then shortened because the engine ellipsized them. Final full visual pass remains pending: the UI helper returned another concurrent game during checking, so further input stopped.

Audio: 803 PCM assets indexed. Binary uses ndsp; this virtual SD lacks /3ds/dspfirm.cdc. Audible output has not been verified. docs/AM-THANH.txt explains the official Luma DSP dump. No firmware is distributed. The owner's 3DS is being repaired.

Delivery: ../DELIVERY/RO3DS-VV-0.2-CHEP-THE.zip (requires original content) and RO3DS-VV-0.2-WINDOWS.zip (offline builder, original 0.128 input required). No saves/settings or private binaries are committed. Title ID 000400000F565700 and /3ds/ro3ds remain fixed.

Next validation: full dialogue/item/skill screens and quest playthrough; own-console DSP audio; physical FBI install-over/HOME/save/load/party. For author updates use catalog_update.py and inspect new/missing strings plus font/code fingerprints. Never blindly accept an unknown binary. See metadata/validation-vv02.json and catalog-audit-vv02.json.
