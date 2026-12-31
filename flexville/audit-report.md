# ZIPPY FLEXVILLE — Audit dữ liệu (pack)

Nguồn: `pack/Zippy-Assets-2500.xlsx` (7 sheet: Start, Totals, Assets, Episodes, Cast guide, Scene cues, Legacy audit), `pack/Flexville/ZG01–ZG50/script.json`+`read.txt`, `pack/Flexville/index.csv`, `pack/legacy/ASSET_QA.csv`, `pack/references/02-mirror.png` (chuẩn Zippy, 1122×1402, SHA256 `c55145551aef564328105317ce50085e7f5f1616744af972d6e66d885c6fc8ab`). Không render, không chạm GitHub, repo chưa clone nên mọi mapping legacy chỉ là candidate.

SHA256 nguồn: xlsx `b51763701e9946a19e96df67efb6334975d34e850a32a99f8ac5b093c3ecec32` · index.csv `0f2996ab75e4e0c3851865f7f50ea201adaff2f37a8161694ed7865ba62d0644` · ASSET_QA.csv `5783dc14d2d544137a0f5e09230b7df40f19cc841ab673c98f6447891b9b6e8b`

## 1. Tổng quan khớp/không khớp

- Tập: **50/50** ID ZG01–ZG50 khớp giữa Episodes, index.csv, thư mục script. Cảnh: **300** (50×6 beat), Scene cues khớp script.json **300/300** về start/end/action/sfx; read.txt = voiceover nối **50/50**; words index = words script **50/50**.
- Target giây: {150: 4, 155: 17, 160: 23, 165: 5, 170: 1} (tổng 7910s = 131.8 phút), khớp Episodes = script.json = index.csv **50/50**, mọi tập 150–170s, scene cuối end_s = target, beat nối liên tục từ 0.
- Assets: **2.500 ID duy nhất**, 0 trùng, 18 nhóm, dãy số mỗi prefix liên tục 1..N, khớp Totals Planned từng nhóm (bảng dưới). Status PLANNED 2.500/2.500; cột Source/File path/Auto/Human/Evidence/Reviewer/SHA256/Notes trống 2.500/2.500 → QA gate formula cho PENDING toàn bộ, Totals QA pass = 0, Pending = 2.500 (formula COUNTIFS, chưa có file bằng chứng). Priority: Pilot 27 (CH-001, CH-002, CH-096, ACT-001, ACT-002, ACT-003, ACT-004, ACT-005, ACT-006, SET-003, PROP-001, PROP-002, PROP-003, PROP-004, GAG-001, GAG-002, GAG-003, VFX-001, VFX-002, VFX-003, SFX-001, SFX-002, SFX-003, SFX-004, SFX-005, SFX-006, VO-001), Episode 1052, Library 1421.
- Brief trùng mẫu: CH-018..140 (123 vai mở rộng) dùng chung **1 brief duy nhất**; KIT/FACE/ENV/MAC/GEAR/ROOM/CITY/MUS/STG/CAM/VO mỗi nhóm 1 brief mẫu cho mọi ID — 2.500 là planning IDs gồm preset/variant/cue (đúng ghi chú Start), không phải 2.500 model độc lập, và chưa có brief thiết kế riêng cho vai mở rộng/library.

| Code | Category | Planned (Totals) | Assets thực đếm | Gắn tập | Priority Pilot/Episode/Library |
|---|---|---|---|---|
| CH | Cast | 140 | 140 | 42 | 3/39/98 |
| KIT | Wearables | 220 | 220 | 0 | 0/0/220 |
| FACE | Expressions | 80 | 80 | 0 | 0/0/80 |
| ACT | Motion | 300 | 300 | 300 | 6/294/0 |
| SET | Locations | 150 | 150 | 8 | 1/7/142 |
| ENV | Lighting | 100 | 100 | 0 | 0/0/100 |
| MAC | Gym machines | 120 | 120 | 0 | 0/0/120 |
| GEAR | Training gear | 100 | 100 | 0 | 0/0/100 |
| ROOM | Furnishings | 250 | 250 | 0 | 0/0/250 |
| CITY | Street and transit | 100 | 100 | 0 | 0/0/100 |
| PROP | Story props | 200 | 200 | 200 | 4/196/0 |
| GAG | Fantasy mechanisms | 150 | 150 | 150 | 3/147/0 |
| VFX | Visual effects | 180 | 180 | 150 | 3/147/30 |
| SFX | Sound effects | 250 | 250 | 228 | 6/222/22 |
| MUS | Original music | 60 | 60 | 0 | 0/0/60 |
| STG | Stings | 40 | 40 | 0 | 0/0/40 |
| VO | Voice profiles | 10 | 10 | 1 | 1/0/9 |
| CAM | Cameras | 50 | 50 | 0 | 0/0/50 |
| **TOTAL** | All categories | **2500** | **2500** | 1079 | — |

## 2. Địa điểm (8 set chính)

- SET-003 **Bolt Gym**: 11 tập (ZG01, ZG07, ZG09, ZG15, ZG20, ZG27, ZG30, ZG35, ZG39, ZG43, ZG50); Assets gắn tập khớp Episodes: True.
- SET-001 **Home**: 8 tập (ZG02, ZG05, ZG14, ZG17, ZG19, ZG25, ZG33, ZG42); Assets gắn tập khớp Episodes: True.
- SET-002 **Apartments**: 7 tập (ZG03, ZG08, ZG10, ZG18, ZG28, ZG36, ZG48); Assets gắn tập khớp Episodes: True.
- SET-004 **Garage**: 6 tập (ZG06, ZG11, ZG24, ZG32, ZG40, ZG47); Assets gắn tập khớp Episodes: True.
- SET-005 **Park**: 5 tập (ZG04, ZG13, ZG29, ZG34, ZG44); Assets gắn tập khớp Episodes: True.
- SET-007 **City Hall**: 5 tập (ZG12, ZG23, ZG37, ZG46, ZG49); Assets gắn tập khớp Episodes: True.
- SET-006 **Market**: 4 tập (ZG16, ZG21, ZG22, ZG31); Assets gắn tập khớp Episodes: True.
- SET-008 **Rooftop**: 4 tập (ZG26, ZG38, ZG41, ZG45); Assets gắn tập khớp Episodes: True.
- SET-009..150 (142 ID) là library chưa gắn tập (Tunnel, River path, Rooftop garden, Wheel chamber, Parade route, Lost property + 17 họ phòng × 8 biến thể). ENV-001..100 = 10 địa điểm × 10 thời tiết/thời điểm (8 set chính + River + Parade). Bối cảnh phụ thiếu: xem gaps.csv category `secondary_set` (7 dòng).

## 3. Cast: 17 vai guide + 123 mở rộng

Cast guide 17 vai khớp Assets CH-001..017 về tên + Suggested episodes **17/17**. 11 vai gốc: CH-001 Zippy, CH-002 Mirror Zip, CH-003 Mom, CH-004 Dad, CH-005 Gran June, CH-006 Pip, CH-007 Bean, CH-008 Mr. Pike, CH-009 Coach Dot, CH-010 Boo, CH-011 Mayor Watt.
6 nữ mới (adult): CH-012 Luna — Adult next-door neighbor and potential romantic lead; lịch guest ZG07, ZG19, ZG30, ZG35, ZG49; CH-013 Ruby — Strongwoman; lịch guest ZG16, ZG26, ZG38, ZG49; CH-014 Mia — Precision trainer; lịch guest ZG07, ZG15, ZG39, ZG46; CH-015 Bella — Smoothie vendor; lịch guest ZG12, ZG17, ZG22, ZG31; CH-016 Nova — Inventor; lịch guest ZG06, ZG24, ZG40, ZG47; CH-017 Zara — Competitive rival; lịch guest ZG04, ZG29, ZG32, ZG46. Lịch Optional guest trong Episodes khớp Cast guide **6/6** (25 lượt guest / 22 tập có guest, 28 tập không guest). Nhưng cả 6 **không xuất hiện trong script.json/read.txt** ở bất kỳ tập guest nào (cameo slot đề xuất, chưa có beat) — gaps.csv `guest_woman_no_script_beat` 25 dòng. VO profile chỉ có Luna (VO-009) + Zara (VO-010), thiếu Ruby/Mia/Bella/Nova.
Co-star theo tập: {'Mirror Zip': 6, 'Gran June': 4, 'Mr. Pike': 6, 'Bean': 4, 'Mom': 4, 'Dad': 6, 'Pip': 6, 'Boo': 4, 'Coach Dot': 6, 'Mayor Watt': 4} (10 vai gốc trừ Zippy; 6 nữ mới chưa làm co-star tập nào).
Vai gốc gắn tập vượt lead (cameo trong script, có CH sẵn nhưng Episodes không liệt kê ở Supporting): **36 lượt** — Mirror Zip@ZG16; Mirror Zip@ZG31; Mirror Zip@ZG49; Mom@ZG12; Mom@ZG48; Dad@ZG02; Dad@ZG03; Dad@ZG07; Dad@ZG19; Dad@ZG42; Dad@ZG49; Dad@ZG50; Gran June@ZG07; Gran June@ZG32; Gran June@ZG49; Gran June@ZG50; Pip@ZG02; Pip@ZG36; Pip@ZG42; Pip@ZG49; Pip@ZG50; Bean@ZG02; Bean@ZG05; Bean@ZG23; Bean@ZG26; Bean@ZG32; Bean@ZG33; Bean@ZG42; Bean@ZG49; Mr. Pike@ZG26; Mr. Pike@ZG48; Mr. Pike@ZG49; Coach Dot@ZG35; Coach Dot@ZG50; Boo@ZG28; Mayor Watt@ZG37.

123 vai mở rộng CH-018..140 theo nhóm: **Member 30**, **Resident 30**, **Neighbor 20**, **Animal 18**, **Fantasy 15**, **Trainer 10**. Cấu trúc: Neighbor 10 nghề×2 (Painter/Baker/Gardener/Doorman/Courier/Retiree/Musician/Tenant/Plumber/Florist), Member 15 môn×2 (Sprinter/Cyclist/Lifter/Dancer/Climber/Rower/Jumper/Boxer/Yogi/Gymnast/Skater/Runner/Acrobat/Swimmer/Walker), Trainer 5 vai×2 (Judge/Spotter/Referee/Instructor/Rival), Resident 15 nghề×2 (Cashier/Tailor/Driver/Clerk/Vendor/Sculptor/Photographer/Mechanic/Engineer/Cleaner/Librarian/Reporter/Usher/Nurse/Farmer), Fantasy 5 loài×3 (Ghost/Robot/Villain/Alien/Giant × Rookie/Veteran/Captain), Animal 9 loài×2 (Snail/Chick/Hamster/Pigeon/Cat/Ant/Duck/Squirrel/Horse × Pocket/Giant). Chỉ 25/123 được gắn tập; 98 ID Library chưa gắn tập. Chi tiết từng vai: cast140.csv.

## 4. ACT / SFX / PROP / GAG / VFX theo tập

- **ACT-001..300**: 6/tập × 50, khớp Episodes Action = Assets gắn tập = Scene cues Action ID **300/300**, tên = 'ZGxx • action'.
- **SFX**: Episodes Sound 300 slot (6/tập) dùng **228 ID duy nhất** SFX-001..228, 44 ID tái dùng nhiều tập (nhiều nhất SFX-006 pop ×7, SFX-048 squeak ×6, SFX-019 whistle ×5); Assets Suggested episodes liệt kê đủ mọi tập dùng lại, khớp Scene cues SFX ID + tên **300/300**. SFX-229..250 (22 ambience bed) là Library chưa gắn tập.
- **PROP-001..200**: 4/tập × 50, khớp Episodes Props = Assets gắn tập, và Story items = tên PROP nguyên văn **200/200** → **0 story item thiếu PROP**. Trùng chức năng character/set: 7 dòng `story_item_overlap` trong gaps.csv.
- **GAG-001..150**: 3/tập (Trigger/Escalation/Payoff), gắn tập đủ 50/50 nhưng **Episodes sheet không có cột GAG** — chỉ tra được từ Assets. Brief GAG lấy action của beat 2/4/6.
- **VFX-001..150**: 3/tập (Opening accent/Comic distortion/Reveal accent), gắn tập đủ 50/50, Episodes sheet cũng **không có cột VFX**; VFX-151..180 là 10 họ hiệu ứng × Burst/Trail/Loop chưa gắn tập.

## 5. Legacy audit 250 ID

- Phân loại: {'character': 2, 'background': 10, 'prop': 150, 'motion': 25, 'vfx': 20, 'sfx': 43}. Trạng thái: PASS 250/250, Technical 10/10 toàn bộ, Proxy 10: 244 / 9: 6 (OG-VFX-010,016,017,018,019, OG-SFX-027 — gaps tonal_detail/motion_variety/soft_onset), Human UNSCORED 250/250, Proof SHA256 duy nhất 250/250 (64 hex). Sheet Legacy audit khớp ASSET_QA.csv **250/250** mọi trường chung (sheet không có cột Name — tên lấy từ ASSET_QA.csv). Decision trong sheet: CHECK 250/250, New ID trống 250/250.
- Đề xuất mapping (legacy-mapping.csv): **CANDIDATE 46** (tên/chức năng khớp rõ, có lý do từng dòng), **CHECK 177**, **NO_REUSE 27** (2 character + 25 motion: không có ID generic tương ứng trong matrix / không khớp cast khoá). **Tuyệt đối không trừ thẳng 250, không khẳng định tái dùng**: repo chưa clone, chưa kiểm file thật, candidate chỉ là ứng viên chờ kiểm file + style + quyền.

## 6. Gaps

- Supporting roles trong Episodes: 73 lượt vai, 34 lượt đã có CH gắn đúng tập, 39 lượt vào gaps (missing/untagged).
- gaps.csv tổng **119 dòng**: cast_cameo_not_in_episodes_sheet 36, supporting_role_missing 34, guest_woman_no_script_beat 25, story_item_overlap 7, secondary_set 7, supporting_role_untagged 5, guest_woman_no_voice_profile 4, cast_tag_spurious 1. Ưu tiên: {'medium': 50, 'low': 49, 'high': 20}. Mỗi dòng có episode, beat (nếu tìm thấy trong script), thiếu gì, đề xuất GAP/CH sẵn, mức ưu tiên.
- Thiếu nhân vật đáng kể nhất (high): Older Zippy/Older Dad (ZG06), Mini ab tenant (ZG08), Baby weight (ZG11), Child ×3 tập (ZG12/41/49 — 140 CH không có vai trẻ em), Shadow (ZG13), Lava monster (ZG27), Game avatar (ZG32), Mini Zippy (ZG33), Moon + Planet class (ZG45), Reverse double (ZG47), Rescue team chưa chốt danh sách (ZG50), crowd/audience rig dùng chung 4 tập.

## 7. Lỗi / không khớp nguyên văn

- Không có mismatch số học/nguyên văn nào trong các đối chiếu tự động ở mục 1–5 (Totals, ID, target, title, co-star, set, words, read.txt, 300 cue, ACT/SFX/PROP gắn tập, story items, cast guide, lịch guest 6 nữ, legacy sheet vs ASSET_QA.csv). Các vấn đề còn tồn là gaps thiết kế/tag ở mục 6 + gaps.csv, nổi bật:
- `CH-133 Animal • Ant • Pocket` Suggested episodes = `ZG03, ZG08, ZG28, ZG30, ZG38, ZG40, ZG43, ZG44` nhưng ant chỉ là supporting ở ZG44 (nghi substring 'ant' trong tenant/assistant/contestant/giant). Tương tự cần rà `CH-032` gắn ZG08 và `CH-084` gắn ZG03.
- Episodes sheet thiếu cột GAG/VFX dù Assets có đủ 3+3 ID/tập; Episodes Supporting không liệt kê cameo vai gốc (36 lượt) và Sofa family/Rescue team chưa chốt thành viên.
- 6 nữ mới có lịch guest nhưng 0 beat trong script; VO thiếu 4/6. Zippy chuẩn theo `references/02-mirror.png` khớp mô tả brief CH-001/README (white round head, orange lightning headband, shorts, white sneakers; Mirror Zip cùng mặt/trang phục, thân hình khổng lồ) — audit này không chấm hình ảnh, chỉ ghi hash/kích thước ở đầu report.

## 8. File xuất + reopen kiểm + SHA256

| File | Dòng dữ liệu (reopen đếm) | SHA256 |
|---|---|---|
| work/audit/assets.csv | 2500 | `faf101720fa729947ec878df3cc3b8da517e32baf6fc725b92275c5685c55a3d` |
| work/audit/episodes.csv | 50 | `a818e820265b62567dbcdcfdf9f054ec2b465f386949464ea076078a0a738475` |
| work/audit/cast140.csv | 140 | `fe9c621c44af510d50b212156cb67ff53b603330249fe814679b2028cc71a4a7` |
| work/audit/legacy-mapping.csv | 250 | `179061fdd106c3803a3b56b3f1f1e99e89a6ec40d6c0b21d040dfcfa0f19dbc3` |
| work/audit/gaps.csv | 119 | `d1f4491e5c3bc533163ee63d4435608159086517e876db413b7ba4f900bec547` |
| work/audit/audit-report.md | (file này) | ghi ở báo cáo cuối, tránh tự tham chiếu |
| work/audit/audit.py | script audit (openpyxl) | `a4eefcd0dc47f02026719f44e93b1f395b25bec22f084cf00a29a2f1429cfceb` |

Kỳ vọng: assets.csv 2.500 · episodes.csv 50 · cast140.csv 140 · legacy-mapping.csv 250 · gaps.csv 119.
