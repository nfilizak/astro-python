"""
SDSS veritabanına SQL sorgusu gönderip sonucu CSV olarak kaydeder.
Send an SQL query to the SDSS database (SkyServer) and save the result as CSV.

Örnek sorgu: tayfı alınmış kuazarların konumu, kırmızıya kayması ve PSF kadirleri.
Example query: positions, redshifts and PSF magnitudes of spectroscopic quasars.

Kullanım / Usage
----------------
    python 02_sdss_sql_sorgu.py                 # varsayılan sorgu, 2000 kuazar
    python 02_sdss_sql_sorgu.py --n 500 --out kuazarlar.csv

Gerekenler / Requirements: astroquery, pandas
"""

import argparse

from astroquery.sdss import SDSS

SORGU = """
SELECT TOP {n}
    s.specObjID, s.ra, s.dec, s.z, s.zErr, s.class,
    p.psfMag_u, p.psfMag_g, p.psfMag_r, p.psfMag_i, p.psfMag_z
FROM SpecObj AS s
JOIN PhotoObj AS p ON s.bestObjID = p.objID
WHERE s.class = 'QSO'
  AND s.zWarning = 0
  AND s.z BETWEEN 0.1 AND 4.0
"""


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--n", type=int, default=2000, help="satır sayısı / number of rows")
    p.add_argument("--out", default="sdss_kuazarlar.csv")
    p.add_argument("--dr", type=int, default=17)
    a = p.parse_args()

    tablo = SDSS.query_sql(SORGU.format(n=a.n), data_release=a.dr, timeout=180)
    if tablo is None or len(tablo) == 0:
        raise SystemExit("Sorgu sonuç döndürmedi. / The query returned no rows.")

    df = tablo.to_pandas()
    df.to_csv(a.out, index=False)
    print(f"{len(df)} satır kaydedildi / rows saved -> {a.out}")
    print(df.describe().round(3).T[["mean", "std", "min", "max"]])


if __name__ == "__main__":
    main()
