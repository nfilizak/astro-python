"""
SDSS'ten bir tayf indirip çizdirir.
Download and plot a spectrum from the Sloan Digital Sky Survey (SDSS).

Kullanım / Usage
----------------
    # Koordinata göre (derece) / by coordinates (degrees)
    python 01_sdss_tayf_indir.py --ra 2.02346 --dec 14.83981

    # Plaka-MJD-fiber numarasına göre / by plate-MJD-fiber
    python 01_sdss_tayf_indir.py --plate 751 --mjd 52251 --fiber 160

Çıktılar / Outputs
------------------
    sdss_spec-<plate>-<mjd>-<fiber>.fits   ham FITS dosyası / raw FITS file
    sdss_spec-<plate>-<mjd>-<fiber>.png    tayf grafiği / spectrum plot

Gerekenler / Requirements: astropy, astroquery, numpy, matplotlib
"""

import argparse

import matplotlib.pyplot as plt
import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord
from astroquery.sdss import SDSS


def tayf_indir(ra=None, dec=None, plate=None, mjd=None, fiber=None,
               yaricap_arcsec=3.0, data_release=17):
    """SDSS tayfını indirir ve astropy HDUList olarak döndürür."""
    if plate is not None:
        sonuc = SDSS.get_spectra(plate=plate, mjd=mjd, fiberID=fiber,
                                 data_release=data_release)
    else:
        konum = SkyCoord(ra * u.deg, dec * u.deg, frame="icrs")
        sonuc = SDSS.get_spectra(coordinates=konum,
                                 radius=yaricap_arcsec * u.arcsec,
                                 data_release=data_release)
    if not sonuc:
        raise SystemExit("Bu konumda SDSS tayfı bulunamadı. / No SDSS spectrum found.")
    return sonuc[0]  # birden çok eşleşme olabilir; ilkini alıyoruz


def tayf_ciz(hdul, dosya_adi):
    """Tayfı (akı ve model) çizer, PNG olarak kaydeder."""
    veri = hdul[1].data                     # HDU1: koadd tayf
    dalgaboyu = 10 ** veri["loglam"]        # Angstrom
    aki = veri["flux"]                      # 1e-17 erg/s/cm^2/Å
    model = veri["model"]

    bilgi = hdul[2].data[0]                 # HDU2: SpecObj bilgileri
    sinif = str(bilgi["CLASS"]).strip()
    z = float(bilgi["Z"])

    fig, ax = plt.subplots(figsize=(11, 4.5))
    ax.plot(dalgaboyu, aki, lw=0.6, color="0.45", label="Akı / Flux")
    ax.plot(dalgaboyu, model, lw=1.2, color="#0e7c86", label="SDSS model")
    ax.set_xlabel("Dalgaboyu / Wavelength [Å]")
    ax.set_ylabel(r"Akı / Flux [$10^{-17}$ erg s$^{-1}$ cm$^{-2}$ Å$^{-1}$]")
    ax.set_title(f"{dosya_adi}  ·  {sinif}  ·  z = {z:.4f}")
    ax.set_ylim(np.nanpercentile(aki, 0.5), np.nanpercentile(aki, 99.5) * 1.15)
    ax.legend(loc="upper right")
    fig.tight_layout()
    fig.savefig(f"{dosya_adi}.png", dpi=150)
    print(f"Grafik kaydedildi / Plot saved: {dosya_adi}.png  (sınıf={sinif}, z={z:.4f})")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ra", type=float, help="Sağ açıklık / RA [derece]")
    p.add_argument("--dec", type=float, help="Dik açıklık / Dec [derece]")
    p.add_argument("--plate", type=int)
    p.add_argument("--mjd", type=int)
    p.add_argument("--fiber", type=int)
    p.add_argument("--dr", type=int, default=17, help="SDSS veri yayımı / data release")
    a = p.parse_args()

    if a.plate is None and (a.ra is None or a.dec is None):
        # Varsayılan örnek / default example (astroquery belgelerindeki konum)
        a.ra, a.dec = 2.02346, 14.83981

    hdul = tayf_indir(a.ra, a.dec, a.plate, a.mjd, a.fiber, data_release=a.dr)
    b = hdul[2].data[0]
    dosya_adi = f"sdss_spec-{int(b['PLATE']):04d}-{int(b['MJD'])}-{int(b['FIBERID']):04d}"
    hdul.writeto(f"{dosya_adi}.fits", overwrite=True)
    print(f"FITS kaydedildi / FITS saved: {dosya_adi}.fits")
    tayf_ciz(hdul, dosya_adi)


if __name__ == "__main__":
    main()
