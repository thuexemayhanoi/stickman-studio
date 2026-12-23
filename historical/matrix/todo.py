"""In việc còn lại của một nhóm: mã, thời kỳ, cần gì, phim nào cần.

    python -m historical.matrix.todo CHR 45 73
    python -m historical.matrix.todo MOT 133 240 --blank     # chỉ các mã chưa có tên
"""
import sys

from .registry_csv import rows

if __name__ == '__main__':
    kind, a, b = sys.argv[1].upper(), int(sys.argv[2]), int(sys.argv[3])
    for r in rows():
        n = int(r['id'][-3:])
        if r['id'].split('-')[1] == kind and a <= n <= b and r['trạng_thái'] != 'ĐÃ KIỂM':
            blank = r['tên'].startswith(('Dành chỗ', 'Gói đạo cụ'))
            if blank or '--blank' not in sys.argv:
                print(r['id'], r['thời_kỳ'], '(chưa có tên)' if blank else r['tên'], r['dùng_trong_phim'], r['trạng_thái'], sep=' | ')
