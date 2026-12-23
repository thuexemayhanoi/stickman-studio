"""Kiểm kê kho cũ theo mã: dùng lại / cần nâng / làm mới cho phim lịch sử. Chỉ đọc kho cũ, không sửa.

    python -m historical.matrix.inventory      # ghi historical/matrix/OLD_ASSET_INVENTORY.csv
"""
import csv
import json
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_name('OLD_ASSET_INVENTORY.csv')
REUSE, UPGRADE, NEW = 'dùng lại', 'cần nâng', 'làm mới'

# Âm cũ là mẫu tổng hợp 48 kHz tự tạo, không gắn với hình Shorts nên phát lại được nguyên dạng.
SFX_REUSE = {'OG-SFX-014', 'OG-SFX-015', 'OG-SFX-016', 'OG-SFX-020', 'OG-SFX-023', 'OG-SFX-035', 'OG-SFX-048', 'OG-SFX-049', 'OG-SFX-050', 'OG-SFX-053',
             'OG-SFX-055', 'OG-SFX-056', *(f'OG-SFX-{n:03d}' for n in range(64, 74))}
SFX_UPGRADE = {'OG-SFX-001', 'OG-SFX-002', 'OG-SFX-003', 'OG-SFX-005', 'OG-SFX-006', 'OG-SFX-008', 'OG-SFX-017', 'OG-SFX-018', 'OG-SFX-021', 'OG-SFX-022', 'OG-SFX-024',
               'OG-SFX-027', 'OG-SFX-033', 'OG-SFX-034', 'OG-SFX-041', 'OG-SFX-054', 'OG-SFX-061', 'OG-SFX-062'}
# mã cũ -> (mã HC gần nhất về công năng, điều phải nâng)
UP = {
    'OG-PROP-006': ('HC-PRP-032', 'ghế phòng tập thành ghế băng sân ga'), 'OG-PROP-020': ('HC-PRP-021', 'bình nhựa thành chum nước'),
    'OG-PROP-021': ('HC-PRP-009', 'cốc thành bát sắt nhà ăn'), 'OG-PROP-029': ('HC-PRP-012', 'giày thể thao thành giày lính thợ há mõm'),
    'OG-PROP-040': ('HC-PRP-034', 'bảng tập thành bảng giờ tàu viết phấn'), 'OG-PROP-042': ('HC-PRP-018', 'giỏ bóng thành giỏ tre có nắp'),
    'OG-PROP-045': ('HC-PRP-006', 'hộp thành thùng gỗ đóng nan'), 'OG-PROP-048': ('HC-PRP-002', 'tờ giấy thành lá thư cầm tay'),
    'OG-PROP-059': ('HC-PRP-027', 'bản đồ giấy thành bản đồ tuyến tàu'), 'OG-PROP-065': ('HC-PRP-035', 'bút chì thành hộp bút màu'),
    'OG-PROP-066': ('HC-PRP-028', 'ba lô thành túi đồ nghề'), 'OG-PROP-074': ('HC-PRP-003', 'bút hiện đại thành bút sắt'),
    'OG-PROP-075': ('HC-PRP-004', 'lọ thành lọ mực và con dấu'), 'OG-PROP-090': ('HC-PRP-019', 'gậy mềm thành que gõ'),
    'OG-PROP-092': ('HC-PRP-010', 'kèn đồ chơi thành kèn bầu'), 'OG-PROP-093': ('HC-PRP-030', 'đèn nhỏ thành đèn khẩn cấp'),
    'OG-PROP-095': ('HC-PRP-001', 'bàn thành bàn viết có đèn dầu'), 'OG-PROP-097': ('HC-PRP-020', 'đèn thành đèn đĩa dầu'),
    'OG-PROP-112': ('HC-BG-020', 'bảng điều khiển thành tủ dây'), 'OG-PROP-120': ('HC-PRP-023', 'xe đẩy thành xe kéo bánh gỗ'),
    'OG-PROP-128': ('HC-PRP-024', 'trống nhỏ thành trống canh trên giá'), 'OG-PROP-148': ('HC-PRP-007', 'phong thư thành bao bưu'),
    'OG-PROP-032': ('HC-PRP-039', 'xe đạp tập thành xe đạp dựng tường'), 'OG-PROP-157': ('HC-PRP-005', 'hộp thiếc ốc thành hộp thiếc đựng thư'),
    'OG-PROP-158': ('HC-PRP-005', 'hộp thiếc ốc thành hộp thiếc đựng thư'), 'OG-PROP-177': ('HC-PRP-002', 'giấy gấp thành lá thư'),
    'OG-MOT-001': ('HC-MOT-030', 'thêm chuẩn bị, vai và mắt'), 'OG-MOT-002': ('HC-MOT-028', 'thêm trọng lượng vật'), 'OG-MOT-006': ('HC-MOT-011', 'thêm lực và nhịp thở'),
    'OG-MOT-007': ('HC-MOT-027', 'thêm bàn tay và đầu'), 'OG-MOT-009': ('HC-MOT-044', 'đổi sang lối chào từng thời kỳ'), 'OG-MOT-010': ('HC-MOT-005', 'thêm tay trên bàn'),
    'OG-MOT-011': ('HC-MOT-007', 'thêm tì gối'), 'OG-MOT-015': ('HC-MOT-023', 'khóa bàn chân'), 'OG-MOT-020': ('HC-MOT-032', 'thêm mắt dẫn đầu'),
    'OG-MOT-021': ('HC-MOT-059', 'chuyển sang biểu cảm giữ'), 'OG-MOT-026': ('HC-MOT-017', 'khóa bàn chân, nhún hông'), 'OG-MOT-027': ('HC-MOT-021', 'khóa bàn chân, đổ thân'),
    'OG-MOT-033': ('HC-MOT-016', 'thêm đổi trọng tâm'), 'OG-MOT-034': ('HC-MOT-040', 'mắt đi trước đầu'), 'OG-MOT-036': ('HC-MOT-054', 'nén cảm xúc thay vì diễn to'),
    'OG-MOT-037': ('HC-MOT-001', 'thở mệt kín đáo'), 'OG-MOT-039': ('HC-MOT-025', 'đổi đẩy thành vác'),
    'OG-VFX-003': ('HC-VFX-001', 'thêm chiều sâu và ánh sáng'), 'OG-VFX-008': ('HC-VFX-028', 'quầng đèn điện ảnh'), 'OG-VFX-011': ('HC-VFX-018', 'giọt thành mực loang'),
    'OG-VFX-017': ('HC-VFX-008', 'luồng khí thành gió cuốn lá'), 'OG-VFX-020': ('HC-VFX-030', 'xóa ngang thành sương lau khung'), 'OG-VFX-022': ('HC-VFX-021', 'vũng nước thành mực nuốt cảnh'),
    'CAM-01': ('HC-CAM-018', 'thêm trôi khẽ, 16:9'), 'CAM-02': ('HC-CAM-003', 'đường cong tốc độ, 16:9'), 'CAM-05': ('HC-CAM-001', 'nhịp thở, 16:9'), 'CAM-08': ('HC-CAM-004', 'cẩu lên, 16:9'),
    'CAM-09': ('HC-CAM-005', 'cẩu hạ, 16:9'), 'BG-07': ('HC-BG-009', 'cầu cảng thành bến Marseille nhiều lớp'),
}
WHY_NEW = {
    'sport_motion': 'động tác thể thao/thi đấu, không dùng trong phim chính kịch', 'basic_motion': 'nhịp trình diễn sân khấu, không phải diễn xuất đời thường',
    'combo': 'chuỗi động tác thi đấu', 'character': 'phân biệt chủ yếu bằng màu, thiếu phục trang và dáng riêng', 'background': 'sàn đấu/phòng tập khung dọc, sai thời kỳ và tỉ lệ',
    'camera': 'khung dọc cho Shorts', 'vfx': 'hiệu ứng nhấn vui, lệch giọng phim', 'prop': 'đồ phòng tập/đồ chơi hiện đại, sai thời kỳ', 'sfx': 'âm nhấn kiểu Shorts, lệch giọng phim',
    'motion': 'động tác hài/thể thao, lệch giọng phim', 'cast_rig': '',
}


def rows():
    packs = [('Thể thao', 'assets/catalog.json'), ('Odd Gym 250', 'assets/odd_gym_250/catalog.json'), ('Odd Gym v2', 'assets/odd_gym_v2/catalog.json')]
    for pack, rel in packs:
        data = json.loads((REPO / rel).read_text())
        for a in data['assets'] if isinstance(data, dict) else data:
            i, kind = a['id'], a['kind']
            if i in SFX_REUSE:
                state, to, why = REUSE, '', 'âm tự tạo, trung tính, phát lại nguyên dạng được; lõi hiện chưa gọi tới'
            elif i in SFX_UPGRADE:
                state, to, why = UPGRADE, '', 'âm đúng loại nhưng khô và ngắn, cần thân âm và không gian'
            elif i in UP:
                state, (to, why) = UPGRADE, UP[i]
            else:
                state, to, why = NEW, '', WHY_NEW[kind]
            yield dict(kho=pack, ma_cu=i, loai=kind, ten=a['name'], ket_luan=state, ma_hc_gan_nhat=to, ly_do=why, giay_phep=a.get('license', ''), nguon=rel)
    for role in ('coach', 'pip', 'robot'):
        yield dict(kho='Odd Gym cast', ma_cu=f'cast:{role}', loai='cast_rig', ten=f'rig Odd Gym {role}', ket_luan=UPGRADE, ma_hc_gan_nhat='historical/core/rig.py',
                   ly_do='rig PIL 11 kênh; phim cần 40 kênh, 2.5D, khẩu hình và phục trang', giay_phep='LicenseRef-StudioOriginal', nguon='assets/odd_gym_cast/__init__.py')


def main():
    data = list(rows())
    with OUT.open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]))
        w.writeheader()
        w.writerows(data)
    for pack in dict.fromkeys(r['kho'] for r in data):
        print(pack, sum(r['kho'] == pack for r in data), dict(Counter(r['ket_luan'] for r in data if r['kho'] == pack)))
    return data


if __name__ == '__main__':
    main()
