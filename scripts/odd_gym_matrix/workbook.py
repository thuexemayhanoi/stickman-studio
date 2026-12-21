"""Append spreadsheet data while keeping formulas and original cell caches."""
from copy import copy
from io import BytesIO
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter, range_boundaries
from openpyxl.worksheet.table import TableColumn

ROOT = Path(__file__).resolve().parents[2]
MATRIX = ROOT/'matrix/odd-gym'
PRODUCTION = MATRIX/'ODDSTICK_GYM_200_FILM_PRODUCTION_MATRIX.xlsx'
SEO = MATRIX/'ODDSTICK_GYM_200_SHORTS_SEO_MATRIX.xlsx'
XML = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
HEADER = 6


def versioned(source):
    return source.with_name(source.stem+'_v2.xlsx')


def records(sheet):
    return list(sheet.iter_rows(min_row=HEADER+1, values_only=True))


def add_columns(sheet, columns, values):
    start = sheet.max_column
    last = len(values)+HEADER
    for i, (title, width) in enumerate(columns,start+1):
        cell = sheet.cell(HEADER,i,title)
        cell._style = copy(sheet.cell(HEADER, start)._style)
        sheet.column_dimensions[get_column_letter(i)].width = width
    for row, entries in enumerate(values,HEADER+1):
        for col, value in enumerate(entries,start+1):
            cell = sheet.cell(row,col,value)
            cell.alignment = Alignment(vertical='top',wrap_text=True)
    if sheet.tables:
        table = next(iter(sheet.tables.values()))
        left, top, right, bottom = range_boundaries(table.ref)
        if (right,bottom) != (start,last):
            raise ValueError(f'Table range differs from appended region: {table.ref}')
        table.ref = f'{get_column_letter(left)}{top}:{get_column_letter(start+len(columns))}{last}'
        table.autoFilter.ref = table.ref
        for title,_ in columns:
            table.tableColumns.append(TableColumn(id=len(table.tableColumns)+1,name=title))


def style_headers(sheet,line,first,last):
    for col in range(first,last+1):
        cell=sheet.cell(line,col)
        cell.fill=PatternFill('solid',fgColor='294657')
        cell.font=Font(color='FFFFFF',bold=True)
        cell.alignment=Alignment(vertical='center',wrap_text=True)


def original_values(xml):
    root = ET.fromstring(xml)
    return {c.attrib['r']: (c.get('t','n'),c.findtext(XML+'v'))
            for c in root.iter(XML+'c') if (c.find(XML+'f') is not None or c.get('t','n')=='n') and c.findtext(XML+'v')}


def save(workbook, source, additional=None):
    """Keep original numeric precision and formula results and populate new count caches."""
    additional = additional or {}
    temp = BytesIO()
    workbook.save(temp)
    target = versioned(source)
    with ZipFile(source) as old, ZipFile(temp) as new, ZipFile(target,'w') as out:
        for member in new.infolist():
            data = new.read(member)
            name = member.filename
            if name.startswith('xl/worksheets/sheet') and name.endswith('.xml'):
                old_cache = original_values(old.read(name)) if name in old.namelist() else {}
                data = apply_cache(data,old_cache | additional.get(name,{}))
            out.writestr(member,data)
    # Round-trip original tables, cell values and formulas before reporting success.
    original = load_workbook(source)
    result = load_workbook(target)
    for left in original:
        right = result[left.title]
        for row in left:
            for cell in row:
                if cell.value is not None and right[cell.coordinate].value != cell.value:
                    raise ValueError(f'Changed source cell {left.title}!{cell.coordinate}')
    cached=load_workbook(target,data_only=True)
    errors=[(s.title,c.coordinate,c.value) for w in (result,cached)
            for s in w for row in s for c in row if c.data_type=='e']
    if errors:
        raise ValueError(f'Workbook error cells: {errors}')
    return target


def apply_cache(data,caches):
    if not caches:
        return data
    root=ET.fromstring(data)
    for cell in root.iter(XML+'c'):
        coordinate=cell.get('r')
        if coordinate in caches:
            kind,value=caches[coordinate]
            cell.set('t',kind)
            node=cell.find(XML+'v')
            if node is None:
                node=ET.SubElement(cell,XML+'v')
            node.text=str(value)
    return ET.tostring(root,encoding='utf-8',xml_declaration=True)
