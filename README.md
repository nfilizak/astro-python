# astro-python

**Astronomi verisiyle Python: örnek kodlar ve ders defterleri**
*Python with astronomical data: example scripts and lesson notebooks*

Dr. Nurten Filiz Ak · Erciyes Üniversitesi, Astronomi ve Uzay Bilimleri Bölümü
Web: [nfilizak.github.io](https://nfilizak.github.io) · Araştırma grubu: [AGNverse](https://agnverse.github.io)

---

## İçerik / Contents

### `examples/` – kısa, tek başına çalışan betikler / short standalone scripts

| Betik / Script | Ne yapar? / What it does |
|---|---|
| `01_sdss_tayf_indir.py` | SDSS'ten koordinat ya da plaka-MJD-fiber ile tayf indirir, FITS ve grafik olarak kaydeder. / Downloads an SDSS spectrum and plots it. |
| `02_sdss_sql_sorgu.py` | SDSS veritabanına SQL sorgusu gönderir, sonucu CSV'ye yazar (örnek: kuazarlar). / Runs an SDSS SQL query and saves a CSV. |
| `03_gaia_kume_hr.py` | Gaia DR3'ten bir açık kümenin yıldızlarını çekip HR diyagramını çizer. / Gaia DR3 cluster HR diagram. |

### `lessons/` – ders defterleri (Jupyter) / lesson notebooks

| Ders / Lesson | Colab |
|---|---|
| İstatistik 1 · Ölçüm hataları ve dağılımlar | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nfilizak/astro-python/blob/main/lessons/istatistik/01_hatalar_ve_dagilimlar.ipynb) |

Tüm dersler gerçek gözlem verisini (SDSS, Gaia, TESS…) **canlı** olarak çeker; bu yüzden internet bağlantısı gerekir.
All lessons query real survey data live, so an internet connection is required.

## Kurulum / Installation

```bash
pip install -r requirements.txt
# veya conda ile / or with conda:
conda install -c conda-forge astropy astroquery numpy scipy pandas matplotlib jupyter
```

Örnek / Example:

```bash
cd examples
python 01_sdss_tayf_indir.py --plate 751 --mjd 52251 --fiber 160
```

## Veri kaynakları / Data credits

- Sloan Digital Sky Survey (SDSS) — https://www.sdss.org
- ESA Gaia — https://www.cosmos.esa.int/gaia
- [astroquery](https://astroquery.readthedocs.io) (Ginsburg et al. 2019)

## Lisans / License

MIT — bkz. / see `LICENSE`.
