#!/usr/bin/env python3
"""Analisis rekaman layar aplikasi untuk laporan evaluasi (Mode B: model punya akses kode).

Pemakaian:
  python3 analisis_rekaman.py REKAMAN.mp4 --keluaran hasil [--langkah 2.5] [--tanpa-gerak]

Hasil di folder --keluaran:
  info.json          durasi, resolusi, jumlah bingkai, laju bingkai rata-rata
  bingkai/           satu bingkai tiap --langkah detik (lebar 360 px) + bingkai.json (waktu tiap file)
  lembar_kontak/     12 bingkai per lembar, berlabel m:ss. Baca SEMUA lembar untuk memetakan alur.
  gerak.json         per bingkai yang berubah: [detik, selisih, dx, dy, keyakinan, selisih_blok_maks]
                     (dx/dy dalam % lebar/tinggi; selisih_blok_maks menangkap animasi kecil seperti lingkaran berputar)
  kejadian.md/.json  KANDIDAT kejadian: geser samping lalu membeku, guliran tersendat,
                     animasi kecil terus-menerus (kemungkinan sedang memuat), perpindahan layar.
Semua kejadian adalah kandidat: pastikan dengan melihat bingkai asli di sekitar waktunya.

Butuh: ffmpeg + ffprobe, numpy, Pillow. opencv-python (cv2) dipakai untuk mengukur geseran;
tanpa cv2, deteksi geser dan tersendat dilewati.
"""
import argparse, json, os, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

try:
    import cv2
except Exception:  # cv2 opsional
    cv2 = None

FONT_KANDIDAT = [
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
    '/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf',
    '/Library/Fonts/Arial Bold.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf',
    'C:/Windows/Fonts/arialbd.ttf',
]


def huruf(ukuran):
    for p in FONT_KANDIDAT:
        if os.path.exists(p):
            return ImageFont.truetype(p, ukuran)
    try:
        return ImageFont.load_default(size=ukuran)
    except TypeError:
        return ImageFont.load_default()


def mmss(t, desimal=False):
    m, s = divmod(t, 60)
    return f'{int(m)}:{s:05.2f}' if desimal else f'{int(m)}:{int(s):02d}'


def jalankan(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def info_video(path):
    j = json.loads(jalankan(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                             'stream=width,height:stream_side_data=rotation:format=duration', '-of', 'json', path]))
    st = j['streams'][0]
    w, h = int(st['width']), int(st['height'])
    rot = 0
    for sd in st.get('side_data_list', []) or []:
        rot = int(sd.get('rotation', 0) or 0)
    if abs(rot) in (90, 270):
        w, h = h, w
    pts = sorted(float(x) for x in jalankan(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                             'packet=pts_time', '-of', 'csv=p=0', path]).split() if x and x != 'N/A')
    dur = float(j['format'].get('duration', pts[-1] if pts else 0))
    return {'lebar': w, 'tinggi': h, 'durasi': round(dur, 2), 'jumlah_bingkai': len(pts),
            'fps_rata': round(len(pts) / dur, 1) if dur else None}, pts


def ambil_bingkai(path, pts, langkah, folder):
    os.makedirs(folder, exist_ok=True)
    sel, last = [], None
    for t in pts:
        if last is None or t - last >= langkah:
            sel.append(t); last = t
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', path, '-vf',
                    f"select='isnan(prev_selected_t)+gte(t-prev_selected_t\\,{langkah})',scale=360:-2",
                    '-fps_mode', 'vfr', os.path.join(folder, 'b_%04d.png')], check=True)
    files = sorted(f for f in os.listdir(folder) if f.startswith('b_') and f.endswith('.png'))
    peta = [{'file': f, 'detik': round(t, 2), 'mmss': mmss(t)} for f, t in zip(files, sel)]
    json.dump(peta, open(os.path.join(folder, 'bingkai.json'), 'w'), indent=1)
    return peta


def lembar_kontak(folder_bingkai, peta, folder, per=12, kolom=6, lebar=240):
    os.makedirs(folder, exist_ok=True)
    f = huruf(18)
    keluar = []
    for k in range(0, len(peta), per):
        grup = peta[k:k + per]
        ims = [Image.open(os.path.join(folder_bingkai, g['file'])).convert('RGB') for g in grup]
        ims = [im.resize((lebar, int(im.height * lebar / im.width))) for im in ims]
        th = max(im.height for im in ims)
        baris = (len(ims) + kolom - 1) // kolom
        c = Image.new('RGB', (kolom * (lebar + 6), baris * (th + 28)), 'white')
        d = ImageDraw.Draw(c)
        for i, (g, im) in enumerate(zip(grup, ims)):
            x, y = (i % kolom) * (lebar + 6), (i // kolom) * (th + 28)
            c.paste(im, (x, y + 26))
            d.text((x + 4, y + 2), f"{g['mmss']}  ({g['detik']:.0f} dtk)", fill=(200, 0, 0), font=f)
        p = os.path.join(folder, f'lembar_{k // per + 1:02d}.png')
        c.save(p); keluar.append(p)
    return keluar


def analisis_gerak(path, pts, w, h):
    W = 162
    H = int(round(h * W / w / 2)) * 2
    y0, y1 = int(H * 0.055), int(H * 0.945)          # buang bilah status dan navigasi
    proc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', path, '-vf', f'scale={W}:{H},format=gray',
                             '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, bufsize=10 ** 8)
    n = W * H
    win = cv2.createHanningWindow((W, y1 - y0), cv2.CV_32F) if cv2 is not None else None
    prev, out, i = None, [], 0
    while True:
        buf = proc.stdout.read(n)
        if len(buf) < n:
            break
        g = np.frombuffer(buf, np.uint8).reshape(H, W)[y0:y1].astype(np.float32)
        if prev is not None:
            beda = np.abs(g - prev)
            diff = float(beda.mean())
            hb, wb = (beda.shape[0] // 9) * 9, (beda.shape[1] // 9) * 9
            blok = float(beda[:hb, :wb].reshape(hb // 9, 9, wb // 9, 9).mean(axis=(1, 3)).max())
            t = pts[i] if i < len(pts) else (pts[-1] if pts else 0)
            if diff > 0.3 or blok > 3:
                dx = dy = r = 0.0
                if win is not None and diff > 0.4:
                    (dx, dy), r = cv2.phaseCorrelate(prev, g, win)
                out.append([round(t, 3), round(diff, 3), round(dx / W * 100, 3), round(dy / (y1 - y0) * 100, 3), round(r, 3), round(blok, 2)])
        prev = g; i += 1
    proc.wait()
    return out


def cari_kejadian(g):
    kej = {'geser_lalu_beku': [], 'gulir_tersendat': [], 'animasi_kecil': [], 'pindah_layar': []}
    berubah = lambda x: x[1] >= 0.8 or abs(x[2]) >= 0.3 or abs(x[3]) >= 0.3   # abaikan derau kompresi
    nyata = [x for x in g if berubah(x)]
    # 1) geser samping kecil lalu layar diam
    for j, x in enumerate(nyata):
        if 1.5 <= abs(x[2]) <= 30 and abs(x[3]) < 0.5 and x[4] > 0.3:
            nx = nyata[j + 1] if j + 1 < len(nyata) else None
            diam = (nx[0] - x[0]) if nx else None
            if diam is not None and diam >= 0.5:
                if nx[1] > 10 or abs(nx[3]) > 1:
                    sesudah = 'tata letak berubah (kemungkinan tab atau layar berpindah)'
                elif abs(nx[2] + x[2]) < 0.5 * abs(x[2]) and nx[4] > 0.3:
                    sesudah = 'isi kembali ke posisi semula'
                elif abs(nx[2]) < 0.5 * abs(x[2]):
                    sesudah = 'isi bergeser pelan kembali'
                else:
                    sesudah = 'berlanjut'
                kej['geser_lalu_beku'].append({'detik': x[0], 'mmss': mmss(x[0], True), 'geser_persen_lebar': round(x[2], 1),
                                               'diam_detik': round(diam, 2), 'sesudahnya': sesudah})
    # 2) guliran tersendat: berhenti >=0,1 dtk di tengah guliran lalu melompat menyusul
    mv = [(x[0], x[3]) for x in g if x[4] > 0.3 and abs(x[2]) < 1 and abs(x[3]) >= 0.08]
    for i in range(4, len(mv)):
        t, dy = mv[i]; gap = t - mv[i - 1][0]
        if not 0.1 <= gap <= 0.7:
            continue
        sebelum = mv[i - 4:i]
        if sebelum[-1][0] - sebelum[0][0] > 0.08:
            continue
        v = float(np.mean([p[1] for p in sebelum]))
        if abs(v) < 0.22 or np.sign(dy) != np.sign(v) or dy / v < 3:
            continue
        kej['gulir_tersendat'].append({'detik': round(t, 3), 'mmss': mmss(t, True), 'jeda_detik': round(gap, 3)})
    # 3) animasi kecil terus-menerus >= 2 dtk (lingkaran berputar / kerangka berkilau)
    mulai = akhir = None
    for x in g:
        kecil = x[1] < 4 and abs(x[3]) < 0.3 and abs(x[2]) < 0.3 and (x[5] if len(x) > 5 else x[1] * 4) > 3
        if kecil:
            if mulai is None or x[0] - akhir > 0.3:
                if mulai is not None and akhir - mulai >= 2:
                    kej['animasi_kecil'].append({'mulai': mmss(mulai, True), 'akhir': mmss(akhir, True), 'detik': round(akhir - mulai, 1)})
                mulai = x[0]
            akhir = x[0]
    if mulai is not None and akhir - mulai >= 2:
        kej['animasi_kecil'].append({'mulai': mmss(mulai, True), 'akhir': mmss(akhir, True), 'detik': round(akhir - mulai, 1)})
    # 4) perpindahan layar (perubahan besar yang bukan geseran)
    last = -9
    for x in g:
        if x[1] > 10 and x[4] < 0.3 and x[0] - last > 0.5:
            kej['pindah_layar'].append({'detik': x[0], 'mmss': mmss(x[0], True)}); last = x[0]
    return kej


def ringkas_tersendat(kej, durasi, jendela=60):
    rows = []
    for a in range(0, int(durasi) + 1, jendela):
        n = [k for k in kej['gulir_tersendat'] if a <= k['detik'] < a + jendela]
        if n:
            rows.append((mmss(a), mmss(min(a + jendela, durasi)), len(n), max(k['jeda_detik'] for k in n)))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('video'); ap.add_argument('--keluaran', default='hasil_analisis')
    ap.add_argument('--langkah', type=float, default=2.5, help='jarak antarbingkai sampel (detik)')
    ap.add_argument('--tanpa-gerak', action='store_true', help='lewati analisis gerak (lebih cepat)')
    a = ap.parse_args()
    os.makedirs(a.keluaran, exist_ok=True)
    info, pts = info_video(a.video)
    json.dump(info, open(os.path.join(a.keluaran, 'info.json'), 'w'), indent=1)
    print('Video:', info)
    peta = ambil_bingkai(a.video, pts, a.langkah, os.path.join(a.keluaran, 'bingkai'))
    lembar = lembar_kontak(os.path.join(a.keluaran, 'bingkai'), peta, os.path.join(a.keluaran, 'lembar_kontak'))
    print(f'{len(peta)} bingkai sampel, {len(lembar)} lembar kontak')
    if a.tanpa_gerak:
        return
    if cv2 is None:
        print('PERINGATAN: opencv-python tidak terpasang; deteksi geser dan tersendat dilewati.', file=sys.stderr)
    g = analisis_gerak(a.video, pts, info['lebar'], info['tinggi'])
    json.dump(g, open(os.path.join(a.keluaran, 'gerak.json'), 'w'))
    kej = cari_kejadian(g) if cv2 is not None else {'geser_lalu_beku': [], 'gulir_tersendat': [], 'animasi_kecil': [], 'pindah_layar': []}
    json.dump(kej, open(os.path.join(a.keluaran, 'kejadian.json'), 'w'), indent=1)
    L = ['# Kandidat kejadian (pastikan dengan melihat bingkainya)', '',
         f"Video {info['lebar']}x{info['tinggi']}, {mmss(info['durasi'])} menit, {info['jumlah_bingkai']} bingkai (~{info['fps_rata']} per detik).", '',
         '## Isi bergeser ke samping lalu layar diam', '']
    L += [f"- {k['mmss']}: geser {k['geser_persen_lebar']}% lebar layar, lalu diam {k['diam_detik']} dtk; sesudahnya {k['sesudahnya']}"
          for k in kej['geser_lalu_beku']] or ['- tidak ada']
    L += ['', '## Guliran tersendat (berhenti >= 0,1 dtk lalu melompat), per menit', '']
    L += [f'- {a_} - {b_}: {n} kali, jeda terpanjang {mx:.2f} dtk' for a_, b_, n, mx in ringkas_tersendat(kej, info['durasi'])] or ['- tidak ada']
    L += ['', '## Animasi kecil terus-menerus >= 2 dtk (kemungkinan sedang memuat)', '']
    L += [f"- {k['mulai']} - {k['akhir']} ({k['detik']} dtk)" for k in kej['animasi_kecil']] or ['- tidak ada']
    L += ['', '## Perpindahan layar', '', ', '.join(k['mmss'] for k in kej['pindah_layar']) or 'tidak ada']
    open(os.path.join(a.keluaran, 'kejadian.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:40]))


if __name__ == '__main__':
    main()
