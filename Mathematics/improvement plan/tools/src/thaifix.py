"""Repair the OBEC math PDF's broken Thai text layer.

Findings (verified against known words):
  * Body fonts (THSarabunPSK, ZapfDingbats bullet lines): plain U+0E33 (ำ) encodes า (SARA AA).
  * 'Ğ' (U+011E) encodes NIKHAHIT U+0E4D; NIKHAHIT + [tone] + า is SARA AM (นĞ้า = น้ำ, Ğำ = ำ).
  * U+F700..F71A are the standard Thai PUA positional variants (shifted marks over ป ฝ ฟ ฬ).
  * Display (DB*) heading fonts use their own private glyphs; headings are not needed for parsing.
"""
import re

PUA = {
    0xF700: '\u0e10', 0xF701: '\u0e34', 0xF702: '\u0e35', 0xF703: '\u0e36', 0xF704: '\u0e37',
    0xF705: '\u0e48', 0xF706: '\u0e49', 0xF707: '\u0e4a', 0xF708: '\u0e4b', 0xF709: '\u0e4c',
    0xF70A: '\u0e48', 0xF70B: '\u0e49', 0xF70C: '\u0e4a', 0xF70D: '\u0e4b', 0xF70E: '\u0e4c',
    0xF70F: '\u0e0d', 0xF710: '\u0e31', 0xF711: '\u0e4d', 0xF712: '\u0e47',
    0xF713: '\u0e48', 0xF714: '\u0e49', 0xF715: '\u0e4a', 0xF716: '\u0e4b', 0xF717: '\u0e4c',
    0xF718: '\u0e38', 0xF719: '\u0e39', 0xF71A: '\u0e3a',
    0xFB01: 'fi', 0xFB02: 'fl',
}


def fix_line(t, font=''):
    t = t.translate(PUA)
    t = t.replace('\u011e', '\u0e4d')                      # Ğ -> nikhahit
    if not font.startswith('DB'):
        t = t.replace('\u0e33', '\u0e32')                  # plain ำ -> า in body fonts
    t = re.sub('\u0e4d([\u0e48-\u0e4b]?)\u0e32', '\\1\u0e33', t)  # ํ [tone] า -> [tone] ำ
    t = re.sub(r'[ \t]+', ' ', t)
    return t
