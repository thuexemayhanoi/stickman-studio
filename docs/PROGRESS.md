# CP01 • CPU foundation • 2026-12-21

Base was main 18f64a2d6458f15dd3fd36268b562043ec978e20. This work remains on a separate branch and has not published anything. The scheduled/batch hold allows three pilots only. 57 storyboards are planned, not rendered.

- 269 original procedural definitions in the reusable asset catalog; eight unittest cases pass. Not every asset is used in the three samples.
- 60 distinct storyboards and seven-beat timelines, ten per requested category, with original English metadata. Scene descriptions are direction, not a claim that every prop or beat was animated.
- Reference bench (4 logical CPUs pinned by taskset; not a dedicated 15 GB machine): three seconds of the same pilot with local FFmpeg. Before the final audio normalization pass, 540×960 drawing + upscale to 1080×1920 at 30 fps = 0.976 s; direct 1080×1920 at 30 = 1.594 s; direct 60 = 2.183 s. Single runs, no upload or download time. Selected native 30 fps for legible vector edges and lower CPU than native 60. Cumulative maximum FFmpeg child RSS for this series reached 426,828 KiB, not combined machine load.
- Audio QA found the first technical drafts were too quiet (~−33 LUFS in MT01 and KB01). Added normalization and a loudness gate, rendered again, and rechecked the decoded masters.
- Final pilots (1080×1920, H.264 30 fps, AAC): MT01 43 s, −17.8 LUFS, −1.7 dBTP; KB01 44 s, −17.8 LUFS, −1.8 dBTP; MMA01 46 s, −17.4 LUFS, −1.7 dBTP. Encode + QA on this host took 31.42, 31.98 and 27.07 s respectively (two workers, includes audio). Per-file SHA and checks in ../qa/evidence/.
- Technical PASS is not aesthetic PASS. Sampled frames are not a physical phone playback, annotated full-motion review or sports expert approval. The renderer uses a first non-contact exhibition rig: IK and stage spacing, not a general two-body collision or momentum solver. Artistic choreography, sport identity and phone playback remain for review. No score of 7.5 or release approval inferred.
- GitHub workflow is manual and restricted to the same three pilots. It was not dispatched here.

## CP02 • Catalog binding, non-contact overlap check and review form

Resumed checked CP01 remote tree at d4c41991e00972bb64583c15ceb507745fbb8047, with main unchanged. Added asset ID binding for motion, camera, VFX, SFX and props. Timeline uses interpolated keyframe offsets, and visible limb/head/torso geometry has a 2D overlap check and conservative fallback for the non-contact staging. Unit tests include a known collision, clear staging, segment crossings, front/rear anchoring checks and invalid asset type. The 60 storyboards still describe 60 different directions; the three renders share an abstract exhibition rig, not three verified sports simulations.

All 12 tests pass. Rerendered only MT01, KB01 and MMA01 into a fresh checkpoint. 43, 44, 46 seconds; final integrated audio -16.1 LUFS for all, true peaks -1.9, -2.0 and -1.9 dBTP. CPU pinned to four logical CPUs; two workers; per-clip full pipeline wall time 34.34, 34.88 and 26.48 s respectively. See qa/evidence/cp02/ for exact file IDs by digest and asset usage. Image sample review does not substitute for watching/hearing the full MP4 on a physical phone. Human scores remain blank, approval pending. No Actions dispatch or publication; local CLI is the tested runner. The manual workflow is in the development branch only.

### CP02 playback spot-check patch

At 10.6 s in KB01, the counter text used screen coordinates while its halo moved with the shot camera. Both now use the same camera transform; final decoded frame checked. Rebuilt and decoded the three pilots against the patched source. MT01 and MMA01 are byte-identical to their previous CP02 export; KB01 has an updated checksum. The receipts above refer to the patched checkpoint. Human rubric remains pending.


## CP03 · Animation Upgrade V2 · 2026-12-21

Forked latest verified CPU foundation HEAD c5b2a74d461b7d2668aaa31fd90365b135cc225a as studio/animation-upgrade-v2. Kept the 60 original episode premises/runtimes and authored 420 explicit asset bindings, with individually directed MT01, KB01 and MMA01. No other full episode was rendered.

### Asset batches
All technical proofs are verified from generated previews (one PNG each, plus 40 WAV). Visual scores are blank and do not substitute for watching the pilots. See [ledger](../qa/ASSET_UPGRADES.csv), [hashes and metrics](../qa/asset_proofs.json) and the accompanying proof ZIP.

| Batch | Count | Technical proofs complete | Human score |
|---|---:|---:|---|
| 01 | 25 | 25 | Not scored |
| 02 | 25 | 25 | Not scored |
| 03 | 25 | 25 | Not scored |
| 04 | 25 | 25 | Not scored |
| 05 | 25 | 25 | Not scored |
| 06 | 25 | 25 | Not scored |
| 07 | 25 | 25 | Not scored |
| 08 | 25 | 25 | Not scored |
| 09 | 25 | 25 | Not scored |
| 10 | 25 | 25 | Not scored |
| 11 | 19 | 19 | Not scored |

### Three pilots and benchmark

- 4 logical CPUs pinned via taskset; host visible RAM approximately 9.7 GiB, not a certified 15 GB runner. RSS is the sampled sum of the render process tree (shared pages may be counted more than once), excluding uploader and benchmark itself. Each pilot rendered and decoded a second time with identical MP4 bytes; first run's RSS measurement was rejected because the kernel did not expose the PID children file. Results below use corrected parent-PID sampling.
- Three-second comparison: 540×960 plus upscale at 30 fps 1.161 s, native 1080×1920 at 30 fps 1.508 s, native 60 fps 2.389 s. Chose native 30 for sharp vector lines and faster processing than 60. Not an end-to-end control experiment.
- All videos are 1080×1920, H.264 30 fps with original procedural AAC, no voices. Video decoded to completion. Sound cues share nominal animation timing and all three are measured at −15.0 LUFS. A decoded visual spot check of nine mobile-size frames confirmed the title strip, distinguishable silhouettes and three recurring visual motifs. No physical iPhone playback, broadcast-quality claim, motion score, or sports review is implied.
- 19 tests and static YAML validation passed. The manual render matrix validates the catalog and writes QA and process metrics; there is no publish job. Workflow was not dispatched (it is in the review branch; no compute charges requested).

| Pilot | Length | End-to-end wall | Tree RSS peak (MiB) | MP4 (bytes) | True peak | Technical | Visual |
|---|---:|---:|---:|---:|---:|---|---|
| MT01 | 43 s | 34.5 s | 1452 | 6,143,551 | -1.9 dBTP | Passed | Pending |
| KB01 | 44 s | 24.8 s | 1458 | 7,039,848 | -2.0 dBTP | Passed | Pending |
| MMA01 | 46 s | 28.2 s | 1433 | 7,638,464 | -2.0 dBTP | Passed | Pending |

The rig's center of mass and grounded support are animation proxies, not a Newtonian impact or technique model. Style differences are staged, non-contact visual choreography. Real phone/audio review, character taste and sporting distinctiveness still need owner judgment. 57 remain locked, no YouTube upload or merge.


Runtime smoke: 269 concrete IDs exercised via production rendering or the production sound synthesizer. Run `python -m qa.runtime_coverage` to repeat; see `qa/evidence/v2/asset-runtime.json` for each generated hash. This does not render an episode or award visual points.

## CP-MATRIX-V2 · Odd Gym assets và ma trận

Nhánh `studio/odd-gym-matrix-v2` bắt đầu tại `2316784`. Thay đổi gồm asset, ma trận và QA, giữ 12 kịch bản pilot, slate thể thao 60 tập, 250 ID cũ và mọi công thức gốc. Hai workbook v2 nằm cạnh bản gốc trong [matrix/odd-gym](../matrix/odd-gym/).

| Nhóm | Asset mới | Chi tiết |
|---|---:|---|
| CHAR | 20 | Tám biểu cảm front và hai góc side/back cho mỗi rig Copper/Slate |
| BG | 10 | 40 lớp PNG back/mid/floor/foreground |
| PROP | 28 | 24 set dressing, 4 đạo cụ kể chuyện |
| MOT | 14 | 14 chu kỳ khép. Walk/run/chase có dữ liệu stride và chân tiếp đất |
| VFX | 3 | Particle burst, vũng nước hình học và spline dây trang trí |
| SFX | 38 | 10 cue hai lớp, 10 ambient loop, 10 room tone theo nền, 8 loop nhịp gõ. PCM 48 kHz, peak cao nhất −4,87 dBFS |
| Tổng | 113 | 363 ID giữa hai catalog |

### Sản xuất

| Có ít nhất một gợi ý asset trên cảnh | Chỉ catalog 250 | Cả hai catalog |
|---|---:|---:|
| Prop | 600/600 | 600/600 |
| BG | 600/600 | 600/600 |
| Motion | 271/600 | 600/600 |
| VFX | 214/600 | 262/600 |
| SFX | 528/600 | 556/600 |

So trước/sau bằng cùng bộ quy tắc với hai tập catalog. Số có gợi ý bao gồm binding gần đúng và cảnh còn thiếu một phần. V2 gán 600 cảnh cho nền bốn lớp và mỗi phim có một cặp set dressing riêng. Motion có fallback `idle-breathe` cho cảnh chưa xác định hành động nhân vật.

- 600 cảnh gồm **0 EXACT**, **404 APPROX**, **196 MISSING**. EXACT đòi mọi nhóm cần thiết khớp rõ. APPROX có gợi ý cần rà theo hành động. MISSING thiếu ít nhất một binding cần thiết. `ENGINE_FEATURE` ghi các yêu cầu dựng riêng.
- [MISSING_v2.csv](../matrix/odd-gym/MISSING_v2.csv) liệt kê toàn bộ 196 cảnh mở, với 163 mục VFX, 44 mục SFX và 6 mục prop. Các mục prop là “nền trắng” ở OG-132 và “dòng” ở OG-167, mỗi mục xuất hiện ở ba cảnh.
- 20 phim lô A, 16 beat mỗi phim, 320 beat có timecode frame 30 fps, hook 0–2 giây và không chữ. [JSON](../beats/) giữ trường và cấu trúc beat của pilot, dùng ID asset trong các slot và thêm `production` cho dữ liệu dựng. Pilot runner vẫn được giới hạn theo 12 ID pilot. Timeline v2 là chỉ dẫn sản xuất cần adapter khi tích hợp, gồm [ENGINE_GAPS](../assets/odd_gym_v2/ENGINE_GAPS.md) cho parallax, khóa chân/điểm tiếp xúc, biến dạng, spline, mask chất lỏng, phản chiếu, occlusion và rig đạo cụ.
- `cover_at`, match cut và khung giờ là đề xuất biên tập. `QA_200` giữ trạng thái gốc, điểm người duyệt là `UNSCORED` và năm trường master/duyệt để trống. Chưa xem hoặc nghe phim hoàn chỉnh.

### SEO

| Giá trị duy nhất | Gốc | v2 |
|---|---:|---:|
| Từ khóa chính / long-tail | 19 | 200 |
| Từ khóa phụ | 7 | 200 |
| Hashtag riêng lẻ | 14 | 600 |
| Bộ ba hashtag | 10 | 200 |

16 long-tail dùng nguyên văn dòng liên quan trong `Tu_khoa`. 184 cụm ghép kết hợp từ khóa nguồn với tình huống riêng của phim, có volume và cạnh tranh `CHƯA ĐO`. Số liệu cụm nguồn có mã truy vết. Mô tả, tag, series, bình luận ghim và khung giờ IN/PK/US đã được điền. KPI trống, trạng thái đối tượng là `CHỜ CHỦ KÊNH QUYẾT`.

### Tái lập và kiểm chứng

```sh
python -m assets.odd_gym_250.qa --reports /workspace/scratch/odd-gym-v1-qa
python -m assets.odd_gym_v2.qa --write-catalog
python -m scripts.odd_gym_matrix.production
python -m scripts.odd_gym_matrix.seo
python -m unittest discover -s tests
```

- QA v1 **250 PASS / 0 FAIL** và v2 **113 PASS / 0 FAIL**, gồm 28 seam SFX, 14 closure/kiểm chân và 10 bộ lớp nền. [Runtime QA](../qa/odd-gym-v2/summary.json) dùng Python 3.12.14, Pillow 13.0.0 và zlib 1.3.2. Chỉ đối chiếu SHA preview trong cùng runtime.
- 34 unittest qua. Mở lại hai workbook bằng openpyxl, đối chiếu giá trị và công thức gốc. LibreOfficeDev 26.8 headless tính lại bản sao, 0 ô lỗi và công thức “Phim lệch tổng thời lượng cảnh” = 0. Giữ bản XLSX do generator tạo để giữ nguyên biểu thức công thức gốc.
- Contact sheet 113 asset ở `out/odd-gym-assets-v2/contact-sheet.png`. Preview PNG/WAV nằm ngoài Git. Đợt này thực hiện trên CPU, không render MP4, upload media, dispatch Actions hoặc gọi API trả phí.

## CP-LOT-A · Render 20 Shorts lô A và video tổng hợp

Nhánh `studio/lot-a-render`, gốc `main` tại `09114eb`. Chủ kênh cho phép render 20 phim lô A và 1 video tổng hợp ở đợt này; các tập khác vẫn ở trạng thái kế hoạch. Chi tiết thay đổi: [LOT_A_CHANGES.md](../LOT_A_CHANGES.md).

### Tính năng engine đã vá

`engine/lot_a.py` đọc `beats/OG-xxx.json` (schema v2 + `production`) và dựng bằng rig hiện có; pilot runner không đổi. Tính năng thêm theo số beat lô A dùng: PARALLAX 4 lớp (60), PROP_RIG (35), SPAWN_SNAP (18), MESH_MORPH (10), OCCLUSION (8), SQUASH đạo cụ (6), FOOT_LOCK + chu kỳ walk/run (5), REFLECTION (3), cùng biểu cảm mặt theo beat. ROPE_SPLINE và LIQUID_MASK không có beat lô A nào cần nên chưa code. Unittest mới: `tests/test_lot_a.py`, `tests/test_lot_a_extras.py`, `tests/test_odd_gym_cast.py`.

### Kết quả QA kỹ thuật (20/20 TECHNICAL_PASS)

1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz, không chữ trên hình. Đo trên MP4 đã encode. Cột engine = khung ra ngoài khung hình / trượt chân (px) / khung chồng lấn. Cột cuối là đọc tự động bằng Claude API trên contact sheet, **không phải điểm người duyệt**.

| Phim | Giây | LUFS | dBTP | Render (s) | Engine | Gag đọc được không cần tiếng (tự động) |
|---|---:|---:|---:|---:|---|---|
| OG-001 | 24 | -15.2 | -2.2 | 157.3 | 0 / 0.0 / 0 | không |
| OG-002 | 28 | -15.1 | -2.2 | 151.4 | 0 / 0.0 / 0 | không |
| OG-021 | 24 | -15.1 | -2.3 | 146.1 | 0 / 0.0 / 0 | có |
| OG-022 | 25 | -15.0 | -1.8 | 149.8 | 0 / 0.0 / 0 | không |
| OG-041 | 20 | -15.1 | -1.3 | 116.8 | 0 / 0.0 / 0 | có |
| OG-042 | 23 | -15.0 | -2.1 | 128.0 | 0 / 0.0 / 0 | không |
| OG-061 | 18 | -15.0 | -2.1 | 109.3 | 0 / 0.0 / 0 | không |
| OG-062 | 24 | -15.1 | -2.1 | 132.5 | 0 / 0.0 / 0 | có |
| OG-081 | 26 | -15.1 | -2.1 | 103.5 | 0 / 0.0 / 0 | không |
| OG-082 | 29 | -15.2 | -2.0 | 124.1 | 0 / 0.0 / 0 | không |
| OG-101 | 25 | -15.0 | -2.0 | 112.0 | 0 / 0.0 / 0 | có |
| OG-102 | 28 | -15.1 | -2.2 | 136.2 | 0 / 0.0 / 0 | không |
| OG-121 | 23 | -15.1 | -1.5 | 122.6 | 0 / 0.0 / 0 | có |
| OG-122 | 26 | -15.0 | -2.0 | 135.9 | 0 / 0.0 / 0 | không |
| OG-141 | 24 | -15.1 | -2.2 | 104.8 | 0 / 0.0 / 0 | không |
| OG-142 | 26 | -15.2 | -2.2 | 132.7 | 0 / 0.0 / 0 | không |
| OG-161 | 23 | -15.1 | -2.3 | 103.6 | 0 / 0.0 / 0 | không |
| OG-162 | 25 | -15.1 | -2.2 | 120.3 | 0 / 0.0 / 0 | có |
| OG-181 | 23 | -15.1 | -2.2 | 115.2 | 0 / 0.0 / 0 | không |
| OG-182 | 27 | -15.2 | -2.3 | 115.9 | 0 / 0.0 / 0 | không |

Tổng thời gian render 20 phim: 42.0 phút CPU wall-clock (tối đa 4 job, taskset 4 CPU).

Video tổng hợp `out/lot-a/compilation/ODD_GYM_LOT_A_COMPILATION.mp4`: 1920×1080, 30 fps, 548,0 giây (9:08), −15,3 LUFS, −4,1 dBTP, TECHNICAL_PASS. Mỗi Short đặt giữa khung với nền procedural cùng phong cách hai bên; 19 đoạn nối 3 giây không chữ (A/B đi qua cửa sang phòng khác, một vai phụ đứng cạnh cửa) với nhạc gõ nguyên bản ở −24 LUFS. Kèm `chapters.txt`, 3 thumbnail 1280×720 không chữ và `seo.json` tiếng Anh (không có số liệu volume tự đặt).

### Lỗi đã thấy và đã sửa

- Bản thử dùng `loudnorm` tuyến tính chỉ đạt −18 LUFS → thay bằng gain + limiter 4× oversample lặp.
- Đạo cụ mờ dần ở beat cuối → giữ nguyên tư thế cuối.
- Đạo cụ nhỏ lơ lửng trên bóng → neo theo đáy thực của hình.
- Gương bị cắt ở cảnh cận → camera giữ đạo cụ trọng tâm trong khung.
- Sau batch đầu, OG-102 −16,6 LUFS và OG-121 −0,5 dBTP sau AAC → thêm `settle_audio` đo lại MP4 đã encode và lệnh `remix`.
- Đọc tự động phát hiện đạo cụ hàng sau như lơ lửng ngang hông (OG-082, OG-141), bóng đổ như diều xám (OG-022), VFX-016 như bóng ma (OG-022) → thêm tỉ lệ chiều sâu, ép dẹt bóng đổ và VFX-016; render lại cả 20.

### Còn tồn

- Đọc tự động đánh dấu 14/20 phim có thể khó hiểu gag khi tắt tiếng (OG-001, 002, 022, 042, 061, 081, 082, 102, 122, 141, 142, 161, 181, 182). Ở OG-082 tấm ván vẫn nảy ở độ cao giữa khung. Cần người xem lại.
- Cột QA_200 Mobile/mute, Hình và âm giữ "Chưa"; điểm người duyệt `UNSCORED`; kết luận vẫn "CHƯA NGHIỆM THU". Chưa có master được duyệt, nên chưa thể xem là sẵn sàng phát hành.
- Ba vai phụ (`assets/odd_gym_cast`, Coach Juniper, Pip, Bolt-114) mới chỉ dùng trong đoạn nối của video tổng hợp.
- Claude API: 42 lần gọi, tổng $1.02 (trần trong code $5, chủ kênh duyệt tới $50). Nhật ký: `qa/lot-a/claude_api_usage.json`.

### Tái lập

```sh
python -m pipeline.lot_a render --jobs 4
python -m pipeline.lot_a_compilation build
python -m pipeline.lot_a_workbook   # --check chỉ kiểm tra
python -m unittest discover -s tests
```

MP4, ZIP và media nằm ngoài Git (`out/` bị gitignore). Gói giao: `out/LOT_A_DELIVERY.zip`.

## CP-LOT-BC · 180 Shorts lô B và C

Nhánh `claude/affectionate-planck-2cyp7w`, gốc `main` tại `6f2562e`. Chủ kênh yêu cầu làm 180 phim còn lại giống 20 phim lô A, dùng Claude API, lưu mỗi phim kèm SRT, thumbnail JPG và JSON SEO lên Drive. Lô này không ghép video dài, chủ kênh sẽ tự ghép sau. Chi tiết: [LOT_BC_CHANGES.md](../LOT_BC_CHANGES.md).

- **Kịch bản beat:** `scripts/odd_gym_matrix/lot_bc.py` gửi dòng matrix của từng phim cho Claude API. API trả về 3/8/5 câu beat, đạo cụ, mô tả và công thức chuyển động. Code kiểm tra từng kết quả trước khi dựng timeline bằng chính generator của lô A. Timeline nằm trong `beats/lot-bc/`, công thức trong `engine/lot_bc_recipes.json`. `beats/` vẫn chỉ chứa 20 phim lô A.
- **Engine:** thêm `stretch` (thay cho ROPE_SPLINE) và `spill` (thay cho LIQUID_MASK). Thêm `clear_hero` để nhân vật không đứng xuyên đạo cụ chính và camera giữ đạo cụ trong khung. Thêm `wide_frame` cho 65 phim mà lần render đầu có nhân vật bị cắt mép. 65 phim này đã render lại, bây giờ 0 khung bị cắt. Lô A không đổi.
- **QA kỹ thuật:** 180/180 `TECHNICAL_PASS`. Độ lớn âm −15,3 đến −14,9 LUFS, đỉnh ≤ −1,0 dBTP. Mỗi phim 19–30 giây, tổng 73,5 phút. Render tổng 371 phút ở 4 job song song.
- **Kiểm tra hình tự động** (Claude API, chỉ để tham khảo): 49/180 phim được đánh giá là hiểu được khi tắt tiếng. Có 922 ghi chú, trong đó 309 mức nặng. Chưa có người duyệt: QA_200 giữ "Chưa"/`UNSCORED`, kết luận "CHƯA NGHIỆM THU".
- **Workbook:** QA_200 ghi cột kỹ thuật cho 200 phim (20 lô A + 180 lô B/C). LibreOffice tính lại: 0 ô lỗi.
- **Claude API:** 448 lần gọi, $12,16 (cộng lô A: $13,18). Nhật ký: `qa/lot-bc/claude_api_usage.json`.
- **Drive:** thư mục "Odd Gym – Lô B+C (180 Shorts)", mỗi phim một thư mục con gồm MP4, SRT, `_thumbnail.jpg`, `_metadata.json`. Media không đưa vào Git.

```sh
python -m scripts.odd_gym_matrix.lot_bc author      # Claude API, lưu cache từng phim
python -m scripts.odd_gym_matrix.lot_bc build
python -m pipeline.lot_a render $(ls beats/lot-bc | sed 's/.json//') --out out/lot-bc --jobs 4
python -m pipeline.lot_a_seo shorts --lot bc --workers 4
python -m pipeline.lot_a_workbook
python -m unittest discover -s tests
```
