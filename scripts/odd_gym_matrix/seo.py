"""Build publication metadata from the local workbook and editorial copy."""
import csv
from pathlib import Path
import re

from openpyxl import load_workbook

from assets.odd_gym_250.qa import dump
from .workbook import SEO, MATRIX, add_columns, records, save, style_headers

COPY = Path(__file__).with_name('seo_copy.tsv')
SERIES = (
    ('Odd Gym Workouts','gym comedy','workout gag','See how Copper and Slate turn the workout into a sight gag.'),
    ('Playground Physics','cartoon physics','impossible physics','Watch how Copper and Slate test the rule behind the surprise.'),
    ('Props With Personality','funny stickman animation','animated objects','Copper and Slate try to keep up with a prop that has plans of its own.'),
    ('Copper and Slate','no dialogue comedy','friendship comedy','A small misunderstanding plays out entirely in gestures.'),
    ('Odd Gym Obstacle Course','stickman parkour','obstacle course','Follow the two stick figures as they test a route through the course.'),
    ('Odd Gym Workshop','animated comedy skit','toy inventions','Copper and Slate test what happens when a miniature invention starts making its own decisions.'),
    ('Puzzles Without Words','stickman puzzle','visual puzzles','Look at the shapes alongside Copper and Slate to spot the clue.'),
    ('Odd Gym Percussion','stick figure animation','original percussion','Watch for movement cues that mark each beat, even with the sound off.'),
    ('Small Makes','visual comedy','paper craft animation','See how Copper and Slate make something new from the objects on their table.'),
    ('Small Stories','emotional short film','small acts of friendship','Copper and Slate work through the little surprise together in this wordless short.'),
)
# Full phrases published in Tu_khoa that fit these individual stories. Use each
# once. Else use a source phrase plus an editorial modifier and mark unmeasured.
MEASURED = {
    1:'funny stickman animation', 3:'funny animation shorts', 6:'funny cartoon shorts',
    21:'cartoon physics reaction', 42:'animated comedy skit', 54:'silent comedy video',
    61:'no dialogue comedy', 65:'animated comedy sketches', 75:'silent funny video',
    84:'parkour chase animation', 91:'stickman parkour race', 98:'loop animation',
    121:'2d animated short film', 122:'suspense comedy animation', 138:'minimalist animation',
    182:'emotional short film',
}
PINNED = (
    'Which part of the workout would you try again?',
    'When did you spot what was making it behave that way?',
    'What would you ask this prop to do next?',
    'Which gesture helped you work out what the two friends meant?',
    'Where would you plant your next step?',
    'What would you put into the workshop next?',
    'Where did you spot the clue before Copper and Slate did?',
    'Which beat could you follow with the sound off?',
    'What would you make with these props?',
    'Which small gesture told you how the friends felt?',
)


def slug(text):
    return ''.join(word.title() for word in re.findall(r'[A-Za-z0-9]+',text))


def metrics(keyword_row):
    return tuple(keyword_row[index] if keyword_row[index] is not None else 'CHƯA ĐO'
                 for index in (8,6))


def run():
    workbook=load_workbook(SEO)
    matrix=workbook['Matrix_200']
    sources={}
    for r in records(workbook['Tu_khoa']):
        if r[4]:
            sources.setdefault(r[4].casefold(),r)
    with COPY.open(encoding='utf8',newline='') as f:
        editorial=list(csv.reader(f,delimiter='\t'))
    rows=records(matrix)
    if len(rows)!=len(editorial) or len(rows)!=200:
        raise ValueError('Each film in Matrix_200 needs one editorial hook')
    data=[]
    for row,(modifier,hook) in zip(rows,editorial,strict=True):
        id,_,_,title=row[1:5]
        number=int(id[-3:])
        group=(number-1)//20
        series,default_seed,topic,description=SERIES[group]
        measured=MEASURED.get(number)
        seed_name=measured or (row[5].casefold() if row[5].casefold() in sources else default_seed)
        source=sources[seed_name]
        keyword=measured or f'{modifier} {seed_name}'
        # Some legacy primaries were alternate phrases. Use measured rows
        # verbatim only where a matching source row actually exists.
        volume,competition=metrics(source) if measured else ('CHƯA ĐO','CHƯA ĐO')
        volume_seed,competition_seed=metrics(source)
        tags=list(dict.fromkeys([keyword,modifier,seed_name,'oddstick gym','copper and slate',
                                 'wordless animation','2d stickman cartoon',
                                 'vertical animation',topic,'original animation']))
        hashtags=(f'#{slug(title.removeprefix("The "))}Short',
                  f'#{slug(modifier)}',f'#OddstickGym{slug(modifier)}')
        pinned=f'{title}: {PINNED[group]}'
        data.append((keyword,modifier,source[4],source[1],volume,competition,volume_seed,
                     competition_seed,f'{hook} {description}',', '.join(tags),' '.join(hashtags),
                     series,'18:00–21:00 IST','18:00–21:00 PKT','18:00–21:00 ET',pinned,
                     'CHỜ CHỦ KÊNH QUYẾT',None,None,None,None,None))

    columns=[('long_tail_v2',62),('Từ khóa phụ v2',34),('Cụm nguồn Tu_khoa',38),
             ('Mã nguồn Tu_khoa',19),('Volume long-tail / tháng',24),('Cạnh tranh long-tail',21),
             ('Volume cụm nguồn / tháng',24),('Cạnh tranh cụm nguồn',22),('English description',94),
             ('Tags v2',89),('Hashtags v2',67),('Playlist / series',30),('IN (giờ địa phương)',22),
             ('PK (giờ địa phương)',22),('US (giờ địa phương)',22),('Pinned comment',77),
             ('MADE_FOR_KIDS',26),('views_48h',15),('views_7d',15),('APV%',12),
             ('stayed_to_watch%',19),('subs/1000 views',16)]
    add_columns(matrix,columns,data)
    before=[len({r[index].casefold() for r in rows}) for index in (5,14,15)]
    before_hashtags=len({tag.casefold() for r in rows for tag in r[15].split()})
    after=[len({r[index].casefold() for r in data}) for index in (0,1,10)]
    after_hashtags=len({tag.casefold() for r in data for tag in r[10].split()})
    if after!=[200,200,200] or after_hashtags!=600:
        raise ValueError(f'Duplicate SEO entries: {after}, {after_hashtags}')
    overview=workbook['Tong_quan']
    first=overview.max_row+2
    for i,items in enumerate([
        ('SEO v2 · duy nhất (không phân biệt hoa thường)','Gốc','v2'),
        ('Từ khóa chính / long-tail',before[0],after[0]),
        ('Từ khóa phụ',before[1],after[1]),
        ('Hashtag riêng lẻ',before_hashtags,after_hashtags),
        ('Bộ 3 hashtag',before[2],after[2]),
        ('Long-tail nguyên văn từ Tu_khoa',None,len(MEASURED)),
        ('Long-tail ghép theo phim, CHƯA ĐO',None,len(data)-len(MEASURED)),
        ('Khung giờ là giả thuyết biên tập theo giờ địa phương, không có lịch xuất bản.',None,None),
        ('Volume và cạnh tranh long-tail chỉ điền khi cụm khớp nguyên văn Tu_khoa.',None,None),
    ],first):
        for col,value in enumerate(items,2):
            overview.cell(i,col,value)
    style_headers(overview,first,2,4)
    save(workbook,SEO)
    report=dict(films=len(data),unique_before=dict(primary=before[0],secondary=before[1],
                                                   hashtags=before_hashtags,hashtag_sets=before[2]),
                unique_after=dict(primary=after[0],secondary=after[1],hashtags=after_hashtags,
                                  hashtag_sets=after[2]),measured_long_tails=len(MEASURED),
                unmeasured_long_tails=len(data)-len(MEASURED))
    dump(MATRIX/'seo_v2_summary.json',report)
    return report


if __name__=='__main__':
    print(run())
