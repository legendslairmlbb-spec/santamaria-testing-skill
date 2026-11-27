#!/usr/bin/env python3
"""Tangkapan layar beranotasi dan tersamarkan dari rekaman (Mode B).

Tiga perintah:
  kisi  REKAMAN.mp4 DETIK [DETIK ...] --keluaran kisi.png
        Bingkai asli dengan kisi koordinat tiap 20 px (label tiap 40 px) untuk memilih kotak.
  buat  SPEK.json
        Satu sampai dua layar berdampingan dengan kotak bernomor dan area yang disamarkan.
  jalur SPEK.json
        Potongan beberapa bingkai disusun ke bawah, dengan waktu dan keterangan di kiri.

Koordinat selalu dalam piksel bingkai ASLI (lihat hasil `kisi`): [x0, y0, x1, y1].

Contoh SPEK untuk `buat`:
{
  "video": "rekaman.mp4", "keluaran": "gambar/tutup_buku.png", "lebar_panel": 600,
  "potong_y": [40, 1048],
  "panel": [
    {"detik": 335, "judul": "Tutup Buku \u00b7 5:35",
     "kotak": [{"xyxy": [28, 146, 232, 216], "nomor": 1},
               {"xyxy": [18, 610, 468, 916], "nomor": 1, "lencana": false},
               {"xyxy": [60, 520, 300, 560], "nomor": 5, "warna": "hijau", "lencana": "kanan"}],
     "samarkan": [[20, 300, 466, 360]]}
  ]
}
Contoh SPEK untuk `jalur`:
{
  "video": "rekaman.mp4", "keluaran": "gambar/geser.png", "skala": 1.25, "garis_x": 18,
  "potongan": [
    {"detik": 185.60, "kotak": [0, 125, 486, 345], "waktu": "3:05,60", "keterangan": "Sebelum diketuk"},
    {"detik": 185.64, "kotak": [0, 125, 486, 345], "waktu": "3:05,64", "keterangan": "Sesudah diketuk:\\nisi bergeser", "samarkan": []}
  ]
}
Warna: merah muda (#D6336C) untuk masalah, hijau (#2B8A3E) untuk hal yang sudah baik.
Samarkan SEMUA data pribadi: nama orang, nomor HP, NIK, email, alamat, foto wajah, tanda tangan,
lokasi/peta, alamat IP, kode atau kunci 2FA, isi notifikasi pribadi.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

MERAH = (214, 51, 108); HIJAU = (43, 138, 62); ABU = (60, 60, 60)
FONT = {'tebal': ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf',
                  '/System/Library/Fonts/Supplemental/Arial Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf'],
        'biasa': ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/dejavu/DejaVuSans.ttf',
                  '/System/Library/Fonts/Supplemental/Arial.ttf', 'C:/Windows/Fonts/arial.ttf']}


def huruf(ukuran, jenis='biasa'):
    for p in FONT[jenis]:
        if os.path.exists(p):
            return ImageFont.truetype(p, ukuran)
    try:
        return ImageFont.load_default(size=ukuran)
    except TypeError:
        return ImageFont.load_default()


_CACHE = {}


def bingkai(video, detik):
    key = (video, float(detik))
    if key not in _CACHE:
        fd, p = tempfile.mkstemp(suffix='.png'); os.close(fd)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(detik), '-i', video, '-frames:v', '1', p], check=True)
        _CACHE[key] = Image.open(p).convert('RGB'); os.remove(p)
    return _CACHE[key].copy()


def samarkan(im, kotak, blok=12):
    x0, y0, x1, y1 = [int(v) for v in kotak]
    c = im.crop((x0, y0, x1, y1)); w, h = c.size
    c = c.resize((max(1, w // blok), max(1, h // blok)), Image.BILINEAR).resize((w, h), Image.NEAREST)
    im.paste(c, (x0, y0))


def perbesar(im, s):
    im = im.resize((int(round(im.width * s)), int(round(im.height * s))), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=2)) if s > 1 else im


def lencana(d, cx, cy, nomor, warna):
    r = 21; f = huruf(28, 'tebal')
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=warna, outline=(255, 255, 255), width=3)
    d.text((cx, cy), str(nomor), fill=(255, 255, 255), font=f, anchor='mm')


def kotak_bernomor(d, ox, oy, s, k, geser_y=0, ukuran=None):
    x0, y0, x1, y1 = k['xyxy']
    if ukuran and (x0 < 0 or y0 < 0 or x1 > ukuran[0] or y1 > ukuran[1]):
        print(f"PERINGATAN: kotak nomor {k.get('nomor')} {k['xyxy']} keluar dari bingkai {ukuran}", file=sys.stderr)
    x0, x1 = ox + x0 * s, ox + x1 * s
    y0, y1 = oy + (y0 - geser_y) * s, oy + (y1 - geser_y) * s
    warna = HIJAU if k.get('warna') == 'hijau' else MERAH
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, outline=warna, width=4)
    pos = k.get('lencana', 'kiri')
    if pos:
        cx, cy = (x1 + 4, y0 - 4) if pos == 'kanan' else (x0 - 4, y0 - 4)
        lencana(d, cx, cy, k['nomor'], warna)


def perintah_kisi(video, daftar, keluaran):
    f = huruf(12)
    panel = []
    for t in daftar:
        im = bingkai(video, t); d = ImageDraw.Draw(im, 'RGBA')
        for v in range(0, im.width, 20):
            d.line([(v, 0), (v, im.height)], fill=(255, 0, 0, 60 if v % 100 else 130))
            if v % 40 == 0: d.text((v + 1, 1), str(v), fill=(220, 0, 0, 255), font=f)
        for v in range(0, im.height, 20):
            d.line([(0, v), (im.width, v)], fill=(0, 0, 255, 60 if v % 100 else 130))
            if v % 40 == 0: d.text((1, v + 1), str(v), fill=(0, 0, 220, 255), font=f)
        d.text((im.width - 90, im.height - 18), f'detik {t}', fill=(0, 140, 0, 255), font=f)
        panel.append(im)
    c = Image.new('RGB', (sum(p.width + 10 for p in panel), max(p.height for p in panel)), 'white')
    x = 0
    for p in panel:
        c.paste(p, (x, 0)); x += p.width + 10
    c.save(keluaran); print(keluaran, c.size)


def perintah_buat(spek):
    video, L = spek['video'], spek.get('lebar_panel', 600)
    M, J = 56, 64
    contoh = bingkai(video, spek['panel'][0]['detik'])
    s = L / contoh.width
    y0w, y1w = spek.get('potong_y', [0, contoh.height])
    TG = int(round((y1w - y0w) * s))
    n = len(spek['panel'])
    can = Image.new('RGB', (M * (n + 1) + L * n, J + TG + M), 'white'); d = ImageDraw.Draw(can)
    for i, p in enumerate(spek['panel']):
        im = bingkai(video, p['detik'])
        for k in p.get('samarkan', []):
            samarkan(im, k)
        besar = perbesar(im, s)
        ox, oy = M + i * (L + M), J
        can.paste(besar.crop((0, int(round(y0w * s)), L, int(round(y0w * s)) + TG)), (ox, oy))
        d.rounded_rectangle([ox - 1, oy - 1, ox + L, oy + TG], radius=6, outline=(200, 200, 200), width=2)
        d.text((ox, 18), p.get('judul', ''), fill=ABU, font=huruf(26, 'tebal'))
        for k in p.get('kotak', []):
            kotak_bernomor(d, ox, oy, s, k, geser_y=y0w, ukuran=im.size)
    os.makedirs(os.path.dirname(spek['keluaran']) or '.', exist_ok=True)
    can.save(spek['keluaran'], optimize=True); print(spek['keluaran'], can.size)


def perintah_jalur(spek):
    video, s = spek['video'], spek.get('skala', 1.25)
    LW, GAP = spek.get('lebar_label', 280), 28
    fw, fk = huruf(26, 'tebal'), huruf(23)
    item = []
    for p in spek['potongan']:
        im = bingkai(video, p['detik'])
        for k in p.get('samarkan', []):
            samarkan(im, k)
        item.append((perbesar(im.crop(tuple(p['kotak'])), s), p))
    lebar = LW + max(c.width for c, _ in item) + 24
    tinggi = [max(c.height, 50 + 30 * len(p.get('keterangan', '').split('\n'))) for c, p in item]
    can = Image.new('RGB', (lebar, sum(tinggi) + GAP * (len(item) + 1)), 'white'); d = ImageDraw.Draw(can)
    y = GAP
    for (c, p), h in zip(item, tinggi):
        can.paste(c, (LW, y))
        d.rounded_rectangle([LW - 1, y - 1, LW + c.width, y + c.height], radius=8, outline=(205, 205, 205), width=2)
        gx = spek.get('garis_x')
        if gx is not None:
            X = LW + (gx - p['kotak'][0]) * s
            for yy in range(y, y + c.height, 14):
                d.line([(X, yy), (X, min(yy + 7, y + c.height))], fill=MERAH, width=3)
        for k in p.get('kotak_bernomor', []):
            kotak_bernomor(d, LW - p['kotak'][0] * s, y, s, k, geser_y=p['kotak'][1])
        d.text((20, y + 6), p.get('waktu', ''), fill=MERAH, font=fw)
        yy = y + 46
        for b in p.get('keterangan', '').split('\n'):
            d.text((20, yy), b, fill=ABU, font=fk); yy += 30
        y += h + GAP
    os.makedirs(os.path.dirname(spek['keluaran']) or '.', exist_ok=True)
    can.save(spek['keluaran'], optimize=True); print(spek['keluaran'], can.size)


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('kisi', 'buat', 'jalur'):
        print(__doc__); sys.exit(1)
    if sys.argv[1] == 'kisi':
        args = sys.argv[2:]
        out = 'kisi.png'
        if '--keluaran' in args:
            i = args.index('--keluaran'); out = args[i + 1]; args = args[:i] + args[i + 2:]
        perintah_kisi(args[0], [float(x) for x in args[1:]], out)
    else:
        spek = json.load(open(sys.argv[2]))
        (perintah_buat if sys.argv[1] == 'buat' else perintah_jalur)(spek)
