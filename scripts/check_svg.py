# SPDX-License-Identifier: LicenseRef-MITNC-1.1
# Rights-Reserved: TDM reserved under EU 2019/790 Art. 4(3), subject to LICENSE
"""Static cover subset. Run with Python 3.9+. Not an SVG sanitizer."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = '{http://www.w3.org/2000/svg}'
TAGS = set('svg title desc defs g use path circle rect ellipse line polygon polyline text tspan textPath linearGradient radialGradient stop clipPath mask pattern symbol'.split())


def check(path):
    data = path.read_text(encoding='utf-8-sig')
    if path.suffix.lower() != '.svg' or re.search(r'<!DOCTYPE|<!ENTITY|<\?(?!xml\s)', data, re.I):
        raise ValueError('仅允许静态 SVG，不接受 DTD、实体声明或处理指令')
    root = ET.fromstring(data)
    if root.tag != NS + 'svg':
        raise ValueError('请声明 SVG 根元素与命名空间')
    w, h = (int(root.get(k, '').removesuffix('px')) for k in ('width', 'height'))
    box = list(map(float, root.get('viewBox','').replace(',', ' ').split()))
    if w <= 0 or 2*w != 3*h or box != [0, 0, w, h]:
        raise ValueError('需要 3:2 正尺寸和匹配的 viewBox')
    ids, refs = set(), set()
    for el in root.iter():
        if el.tag.removeprefix(NS) not in TAGS or not el.tag.startswith(NS):
            raise ValueError('不支持元素 ' + el.tag)
        if 'id' in el.attrib:
            name = el.get('id')
            if not name or name in ids:
                raise ValueError('空或重复 ID ' + name)
            ids.add(name)
        for attr, value in el.items():
            key = attr.removeprefix('{http://www.w3.org/1999/xlink}').lower()
            if key.startswith(('on','{')) or key in ('style','src','base') or re.search(r'data:|javascript:|://|/\*|\\', value, re.I):
                raise ValueError('不支持属性或值 ' + attr)
            if key == 'href' or re.search(r'url\s*\(', value, re.I):
                fmt = r'#([\w.-]+)' if key == 'href' else r'url\(#([\w.-]+)\)'
                match = re.fullmatch(fmt, value.strip())
                if not match:
                    raise ValueError('仅允许本地 ID 引用 ' + key)
                refs.add(match[1])
    if refs - ids:
        raise ValueError('缺少 ID ' + str(refs - ids))
    if not any(el.tag in {NS + t for t in 'path circle rect ellipse line polygon polyline text'.split()} for el in root.iter()):
        raise ValueError('缺少绘图元素')
    return f'{w}×{h} SVG 结构通过，仍需目检'


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('python check_svg.py cover.svg')
    try:
        print(check(Path(sys.argv[1])))
    except (OSError, ValueError, ET.ParseError) as exc:
        sys.exit(str(exc))
