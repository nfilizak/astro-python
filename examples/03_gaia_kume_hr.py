"""
Gaia DR3'ten bir açık yıldız kümesinin (varsayılan: Ülker / Pleiades) yıldızlarını çekip
renk–parlaklık (HR) diyagramını çizer.
Query Gaia DR3 for an open cluster (default: the Pleiades) and plot its
colour–magnitude (HR) diagram.

Kullanım / Usage
----------------
    python 03_gaia_kume_hr.py
    python 03_gaia_kume_hr.py --ra 66.75 --dec 15.87 --r 3 --plx-min 18 --plx-max 25   # Hyades

Gerekenler / Requirements: astroquery, numpy, matplotlib
"""

import argparse

import matplotlib.pyplot as plt
import numpy as np
from astroquery.gaia import Gaia

ADQL = """
SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec,
       phot_g_mean_mag, bp_rp
FROM gaiadr3.gaia_source
WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {r}))
  AND parallax BETWEEN {plx_min} AND {plx_max}
  AND parallax_over_error > 10
  AND bp_rp IS NOT NULL
"""


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ra", type=float, default=56.75, help="küme merkezi RA [derece]")
    p.add_argument("--dec", type=float, default=24.12, help="küme merkezi Dec [derece]")
    p.add_argument("--r", type=float, default=2.0, help="arama yarıçapı [derece]")
    p.add_argument("--plx-min", type=float, default=6.5, help="en küçük paralaks [mas]")
    p.add_argument("--plx-max", type=float, default=8.5, help="en büyük paralaks [mas]")
    a = p.parse_args()

    job = Gaia.launch_job_async(ADQL.format(ra=a.ra, dec=a.dec, r=a.r,
                                            plx_min=a.plx_min, plx_max=a.plx_max))
    t = job.get_results()
    print(f"{len(t)} yıldız bulundu / stars found")

    # Mutlak kadir: M_G = G + 5 log10(paralaks[mas]) - 10
    MG = t["phot_g_mean_mag"] + 5 * np.log10(t["parallax"]) - 10

    fig, ax = plt.subplots(figsize=(5.5, 7))
    ax.scatter(t["bp_rp"], MG, s=4, color="#102542", alpha=0.7)
    ax.invert_yaxis()
    ax.set_xlabel(r"$G_{BP} - G_{RP}$ [kadir / mag]")
    ax.set_ylabel(r"$M_G$ [kadir / mag]")
    ax.set_title("Gaia DR3 renk–parlaklık diyagramı")
    fig.tight_layout()
    fig.savefig("gaia_hr.png", dpi=150)
    t.write("gaia_kume.csv", format="csv", overwrite=True)
    print("Kaydedildi / Saved: gaia_hr.png, gaia_kume.csv")


if __name__ == "__main__":
    main()
