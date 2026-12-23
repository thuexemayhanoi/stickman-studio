"""Tên gọi tiếng động và nhạc dùng trong ba đoạn thử -> mã trong historical/audio/CATALOG.md. A: nền lặp, S: tiếng rời, M: nhạc."""


def _ids(kind, **q):
    return {k: f'HC-{kind}-{n:03d}' for k, n in q.items()}


A = _ids('SFX', gio_van=2, lan_dem=9, xuong_xa=14, dong_ho=20, kho_rong=27, dem_vay=28, dam_dong=31, chim_som=41, ga_ngam=42, dien_u=44, nhieu=45, dam_ham=55)
S = _ids('SFX', but=4, giay=5, dau=7, coi_ca=12, tuyet=19, dao_tre=22, the_tre=23, thoc=24, cua_go=26, cuoi_dam=32, chan_go=38, chan_da=39,
         chuong_may=46, nhac_ong=47, cau_dao=49, den_tat=50, loa_chuong=52, rung=54, tram_nhan=63, ao=40)
M = _ids('MUS', ww1_ru=1, ww1_nen=2, ww1_ket=6, cq_nen=7, cq_hang=10, cq_that=11, cq_ket=12, ww3_nen=13, ww3_day=14, ww3_toi=15, ww3_ket=17)
