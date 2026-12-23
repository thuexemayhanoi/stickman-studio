"""Ánh sáng và màu theo thời kỳ. Bối cảnh vẽ bằng màu trung tính ban ngày, `Look` biến thành giờ và không khí."""
from dataclasses import dataclass, replace

from .draw import Light


@dataclass(frozen=True)
class Look:
    ambient: tuple = (1., 1., 1.)       # nhân màu nền
    actor: tuple = (1., 1., 1.)         # nhân màu nhân vật (thường sáng hơn nền một nấc)
    haze: str = '#c9cdd2'               # màu khí quyển ở xa
    haze_k: float = .35                 # độ đậm khí quyển ở lớp xa nhất
    dx: float = -.6
    dy: float = -.7
    rim: str = '#ffe2b0'
    rim_k: float = .7
    shade: str = '#141828'
    shade_k: float = .30
    keys: tuple = ()                    # ((x, y, r, màu, alpha, nhấp nháy), ...) theo tọa độ thế giới
    vignette: float = .42
    vignette_c: str = '#07070d'
    wash: tuple = ()                    # (màu, alpha, chế độ hòa) phủ toàn khung
    grain: float = .10                  # hạt phim, thêm khi mã hóa bằng ffmpeg noise

    def light(self):
        return Light(self.dx, self.dy, self.rim, self.rim_k, self.actor, self.shade, self.shade_k)

    def but(self, **k):
        return replace(self, **k)


LOOKS = {
    # Thế chiến I: than, thép, giấy ố
    'ww1_lan_dem': Look((.40, .41, .52), (.80, .74, .74), '#2b3350', .45, .75, -.35, '#ffb25e', .95, '#0d1024', .50, (), .62, '#05060d', (('#ff9a3d', .05, 'Screen'),), .12),
    'ww1_nha_may': Look((.66, .62, .56), (.86, .82, .76), '#9a8c78', .55, -.5, -.85, '#ffe0a6', .75, '#1c1a20', .36, (), .50, '#0c0a08', (('#c98a3c', .09, 'SoftLight'),), .13),
    'ww1_van_phong': Look((.74, .70, .62), (.92, .88, .82), '#c7b592', .30, -.8, -.5, '#fff0c9', .8, '#231c1c', .32, (), .48, '#0f0a06', (('#d8b070', .10, 'SoftLight'),), .11),
    'ww1_ben_cang': Look((.70, .74, .80), (.86, .87, .90), '#b7c0c9', .62, -.4, -.9, '#e8f0f6', .55, '#1c2230', .26, (), .40, '#0a0d14', (('#8fa3b8', .10, 'SoftLight'),), .12),
    'ww1_binh_minh': Look((.86, .74, .70), (.95, .87, .82), '#f0c9a0', .58, .85, -.35, '#ffd08a', .95, '#241c30', .34, (), .40, '#120a10', (('#ff9f5a', .10, 'SoftLight'),), .10),
    # Chiến Quốc: đất nện, sơn mài, khói
    'cq_kho_thoc': Look((.52, .45, .38), (.88, .80, .70), '#6b5236', .42, .65, -.6, '#ffc873', .95, '#140d12', .46, (), .60, '#090503', (('#e0923a', .08, 'Screen'),), .12),
    'cq_ngay_gio': Look((.90, .82, .68), (.95, .90, .82), '#dcc59a', .62, -.6, -.8, '#fff0c4', .75, '#2a1f1c', .30, (), .38, '#150d06', (('#d9a55a', .12, 'SoftLight'),), .11),
    'cq_dem_vay': Look((.36, .38, .50), (.76, .70, .70), '#26304c', .50, .6, -.5, '#ff9e4a', 1., '#090b1a', .52, (), .64, '#04050b', (('#ff7a2a', .04, 'Screen'),), .13),
    'cq_som_mai': Look((.80, .80, .78), (.93, .91, .88), '#d6d8cf', .70, .8, -.45, '#fff2cf', .85, '#1f222c', .28, (), .36, '#0b0d10', (('#e7d9ae', .10, 'SoftLight'),), .10),
    # Thế chiến III giả tưởng: huỳnh quang lạnh, đèn khẩn đỏ, bóng tối
    'ww3_ga_dem': Look((.44, .54, .60), (.80, .87, .90), '#27414c', .48, -.35, -.95, '#bff4ff', .85, '#07121c', .44, (), .58, '#02070b', (('#2fb6c9', .05, 'Screen'),), .12),
    'ww3_khan_cap': Look((.46, .26, .28), (.84, .56, .54), '#3a1016', .45, .6, -.7, '#ff5a48', 1., '#0c0408', .52, (), .66, '#050103', (('#ff2a1c', .05, 'Screen'),), .13),
    'ww3_mat_dien': Look((.15, .18, .24), (.40, .44, .54), '#0c121c', .40, .7, -.3, '#8fd0ff', .9, '#020409', .62, (), .74, '#010204', (), .14),
    'ww3_phong_day': Look((.50, .48, .46), (.86, .80, .74), '#3b3a36', .36, .75, -.45, '#ffc277', .95, '#0c0f16', .46, (), .60, '#040507', (('#ffb050', .05, 'Screen'),), .12),
    # Trung cổ, Thế chiến II: cho giai đoạn mở rộng và cảnh kiểm
    'med_lang_chieu': Look((.88, .72, .56), (.95, .86, .76), '#e8b77c', .60, .85, -.35, '#ffd58a', .95, '#2a1a26', .36, (), .42, '#140a08', (('#ff9a4a', .10, 'SoftLight'),), .11),
    'ww2_pho_mua': Look((.56, .60, .66), (.80, .82, .86), '#7f8b98', .60, -.5, -.8, '#dce8f2', .6, '#131a26', .34, (), .52, '#070a10', (('#5e7890', .12, 'SoftLight'),), .13),
    'trung_tinh': Look(vignette=.25, grain=.06, rim_k=.5, haze_k=.25),
}
