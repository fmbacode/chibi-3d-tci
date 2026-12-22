# TREES Chibi 3D Studio

Repository aset karakter chibi 3D untuk aplikasi web berbasis Three.js. `index.html` mengambil daftar aset dari manifest JSON dan memuat model GLB melalui path relatif di dalam repository.

## Isi repository

```text
trees-chibi-3d-studio/
├── index.html
├── README.md
├── .gitignore
├── .nojekyll
├── .github/workflows/deploy-pages.yml
├── docs/
│   └── ASSET_PIPELINE.md
├── scripts/
│   └── validate_manifest.py
└── assets/
    ├── 00_manifest/
    │   ├── chibi_assets_manifest.json
    │   └── reference-character.webp
    ├── 01_base_body/
    │   ├── chibi-adventurer-character.glb
    │   └── variants/
    │       └── chibi-adventurer-reference-palette.glb
    ├── 02_hair/
    ├── 03_outfits/
    │   ├── tops/
    │   └── bottoms/
    ├── 04_shoes/
    ├── 05_textures_pbr/
    ├── 06_animations/
    ├── 07_accessories/
    ├── 08_previews/
    └── 09_exports/
```

## Menjalankan aplikasi

Karena aplikasi menggunakan JavaScript modules dan `fetch()` untuk membaca manifest/GLB, jangan mengandalkan pembukaan `index.html` langsung melalui `file://`.

**Opsi A — GitHub Pages (disarankan)**

1. Buat repository GitHub bernama `trees-chibi-3d-studio`.
2. Ekstrak ZIP ini, lalu unggah **isi folder** `trees-chibi-3d-studio` ke root repository (bukan folder luarnya, dan bukan file ZIP-nya saja).
3. Buka **Settings → Pages**.
4. Pada **Build and deployment → Source**, pilih **GitHub Actions**.
5. Push ke branch `main`. Workflow di `.github/workflows/deploy-pages.yml` akan menerbitkan situs.
6. Buka URL Pages yang muncul di bagian Settings → Pages atau hasil workflow.

**Opsi B — server lokal**

Dari root repository jalankan:

```bash
python -m http.server 8000
```

Lalu buka `http://localhost:8000`.

## Cara menambahkan aset baru

1. Simpan file pada folder kategorinya, misalnya `assets/02_hair/hair-spiky-blonde.glb`.
2. Tambahkan entry ke array `modularAssets.hair` pada `assets/00_manifest/chibi_assets_manifest.json`.
3. Gunakan path relatif dari root repository, diawali `./assets/`.
4. Jalankan `python scripts/validate_manifest.py` untuk memeriksa path yang didaftarkan.

Contoh entry:

```json
{
  "id": "hair-spiky-blonde",
  "name": "Spiky Blonde Hair",
  "file": "hair-spiky-blonde.glb",
  "path": "./assets/02_hair/hair-spiky-blonde.glb",
  "format": "glb",
  "category": "hair",
  "tags": ["blonde", "spiky"],
  "status": "ready"
}
```

> Catatan: versi saat ini sudah memuat **base body GLB dari manifest**. Folder hair/outfit/shoes/accessories/animations dan daftar manifestnya disiapkan sebagai library aset berikutnya; UI saat ini belum melakukan swapping komponen modular tersebut secara otomatis. Model base yang tersedia masih berupa merged mesh, sehingga pewarnaan dilakukan berdasarkan area mesh/UV oleh customizer.

## Catatan ukuran, performa, dan lisensi

- Gunakan `.glb` untuk model dengan tekstur yang ingin dibawa bersama file model.
- Untuk tekstur terpisah, gunakan PNG/JPG/WebP; untuk PBR, beri nama konsisten seperti `*_basecolor`, `*_normal`, `*_roughness`, dan `*_metallic`.
- Usahakan tekstur 1K–2K untuk aset karakter web, kecuali benar-benar memerlukan resolusi lebih tinggi.
- GitHub membatasi ukuran satu file biasa; untuk file besar, pertimbangkan Git LFS.
- Repository dapat menjadi publik saat GitHub Pages aktif. Pastikan izin redistribusi model hasil Mint sudah sesuai sebelum membuat repository publik.

## Teknologi

- Three.js 0.160.0 (diambil dari jsDelivr CDN melalui import map)
- GLTFLoader dan GLTFExporter
- GitHub Pages + GitHub Actions
