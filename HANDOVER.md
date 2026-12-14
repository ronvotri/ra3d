# RO3DS 0.135 / VV-0.5

Run tools/audit_locale.py on the original supported binary, then tools/audit_catalog.py and the unit tests before building. Inspect metadata/validation-vv05.json for the tested scope. The private full ZIP is RO3DS-0.135-VV05-VIET-HOA-DAY-DU.zip. The 32 content files remain those of 0.135. Keep saves private. Machine-assisted translations still need contextual review on device.

## Previous builds

# RO3DS 0.135 / VV-0.4 • 2026-12-15

Use work/source-originals/ro3ds-0.135.3dsx from the parent directory, with 32 matching 0.135 packages. The old content sets are retired. See metadata/validation-vv04.json and docs/LOG-CAP-NHAT.txt. The locale table now has 5931 pairs. Coverage is partial. Retain the previous catalog in Git history. Preserve Title ID and user data. Only the private full ZIP is delivered locally.

## Historical notes

# RO3DS 0.129.1 / VV-0.3 — 2026-12-04

Updated at owner's request from private 0.128 to 0.129.1. Author LEEME says skill/item/equipment icon fix and Ayothaya bestiary drop fix. All 32 external content packages are byte-identical. Embedded ROMFS changes only content.index and ui/icons.t3x (2,369 other files identical). No engine source; not every claimed fix independently exercised.

All 9,022 old catalog IDs retained; new weapon-type label translated. Total 9,023 catalog entries / 8,992 changed strings / 15,099 redirected references. Source/printf/numeric/NFC/relocation/CFNT coverage checks and 10 tests passed. libctru function fingerprints still match at new code offsets. Final localized ROMFS exactly equals new source ROMFS. Font and Vietnamese layout retained.

CIA installed over the previous portable profile. New installed content matches CXI. Visually observed main menu, old Ron selection, training map and updated skill icons. Two compact equipment labels subsequently shortened; final CIA reinstalled and booted by CLI, correct program ID in log. Embedded Windows builder reproduces final CXI/3DSX. Full playthrough, Ayothaya drops, all icons, physical 3DS and audible audio remain untested.

Current ready-to-copy game: ../3ds and ../cia. Original binaries: ../work/source-originals/ro3ds-0.128.3dsx and ro3ds-0.129.1.3dsx; immutable. Shared original 32 content files remain in ../3ds/ro3ds/content. The duplicate extracted 0.129.1 folder and obsolete deliveries/builds/MT environment are removed after verification, with old emulator save/config copies preserved under work. See ../DON-DEP.txt.

Current delivery: ../DELIVERY/RO3DS-0.129.1-VV03-CHEP-THE.zip (update; keep original content) and RO3DS-0.129.1-VV03-WINDOWS.zip (offline builder requiring original 0.129.1). No private game or saves in Git. Keep Title ID 000400000F565700 and /3ds/ro3ds across updates. New releases require source-hash/catalog/font review; never blindly accept.

Packaging correction at owner request: DELIVERY now contains only RO3DS-0.129.1-VIET-HOA-DAY-DU.zip with all 32 content packages, localized 3DSX, CIA and short TXT instructions. Previous split update/Windows ZIPs deleted after full archive CRC verification. This is a local private complete game package; never upload game binaries/content to GitHub. Gameplay checks unchanged.
