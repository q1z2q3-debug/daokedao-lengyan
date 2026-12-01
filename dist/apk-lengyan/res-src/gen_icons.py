#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""楞严经 APK 图标生成。

源图为作者提供的专属手绘（金莲＋光柱，深蓝底），置于同目录 source.png。
本脚本只做工程适配：清理右下角 AI 生成水印、按档位缩放、派生前景层与单色层，
不改图意、不二次抠图、不更换主体。

输出到 ../app/src/main/res：
  mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}/ic_launcher.png  legacy 整图
  mipmap-xxxhdpi/ic_launcher_foreground.png                1024 前景层
  mipmap-xxxhdpi/ic_launcher_monochrome.png                1536 单色层
  values/icon_colors.xml                                    自适应图标底色
"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, '..', 'app', 'src', 'main', 'res')
SRC = os.path.join(HERE, 'source.png')

# 水印区域（1024 原图右下角「元宝 AI生成」标记），去水印时用邻近深蓝底补平。
WM_BOX = (916, 965, 996, 1013)
# 自适应图标底色（图底四角深蓝均值）
BG = '#060D15'

SIZES = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}


def clean_watermark(im):
    """用水印左侧同高度的深蓝条带复制覆盖水印块，边缘留 3px 羽化，避免硬边。"""
    im = im.convert('RGB')
    x0, y0, x1, y1 = WM_BOX
    band = im.crop((x0 - 30, y0, x0 - 4, y1))  # 左侧邻近纯色条带
    band = band.resize((x1 - x0, y1 - y0))
    out = im.copy()
    out.paste(band, (x0, y0))
    # 边缘羽化：对 bbox 外圈 3px 做与邻域的简单混合
    feather = 3
    for dx in range(feather):
        alpha = (feather - dx) / feather
        for x in (x0 - 1 - dx, x1 + dx):
            if 0 <= x < im.width:
                col = [round((1 - alpha) * im.getpixel((x, (y0 + y1) // 2))[i] +
                             alpha * BG_RGB[i]) for i in range(3)]
                for y in range(y0, y1):
                    out.putpixel((x, y), tuple(col))
    return out


BG_RGB = tuple(int(BG[i:i + 2], 16) for i in (1, 3, 5))


def main():
    src = Image.open(SRC).convert('RGB')
    cleaned = clean_watermark(src)

    # legacy 五档整图
    for q, sz in SIZES.items():
        out = os.path.join(RES, f'mipmap-{q}', 'ic_launcher.png')
        cleaned.resize((sz, sz), Image.LANCZOS).save(out)
        print('legacy', q, sz)

    # 前景层 1024（对齐系列惯例：整图入前景，底色由 background 层垫底）
    fg = cleaned.resize((1024, 1024), Image.LANCZOS)
    fg.save(os.path.join(RES, 'mipmap-xxxhdpi', 'ic_launcher_foreground.png'))
    print('foreground 1024')

    # 单色层 1536（灰度）
    mono = cleaned.convert('L').resize((1536, 1536), Image.LANCZOS)
    mono.save(os.path.join(RES, 'mipmap-xxxhdpi', 'ic_launcher_monochrome.png'))
    print('monochrome 1536')

    # 自适应底色
    os.makedirs(os.path.join(RES, 'values'), exist_ok=True)
    xml = ('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
           f'    <color name="ic_launcher_background">{BG}</color>\n</resources>\n')
    open(os.path.join(RES, 'values', 'icon_colors.xml'), 'w', encoding='utf-8').write(xml)
    print('background', BG)


if __name__ == '__main__':
    main()
