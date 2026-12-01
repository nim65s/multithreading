#!/usr/bin/env python

import asyncio
import time

import httpx

URLS = [
    "https://www.upssitech.eu/",
    "https://www.upssitech.eu/actualites-upssitech/",
    "https://www.upssitech.eu/admissions-ingenieur/",
    "https://www.upssitech.eu/admissions-prepa-upssitech-campagne-2026/",
    "https://www.upssitech.eu/category/a-la-une/",
    "https://www.upssitech.eu/contact/",
    "https://www.upssitech.eu/en/",
    "https://www.upssitech.eu/formation/",
    "https://www.upssitech.eu/formation/departement-genie-civil-geotechnique-gcgeo/",
    "https://www.upssitech.eu/formation/departement-systemes-de-telecommunications-reseaux-informatiques-stri/",
    "https://www.upssitech.eu/formation/departement-systemes-robotiques-interactifs-sri/",
    "https://www.upssitech.eu/formation/departement-systemes-robotiques-interactifs-sri/pge/",
    "https://www.upssitech.eu/formation/prepa-upssitech/",
    "https://www.upssitech.eu/formation/vae/",
    "https://www.upssitech.eu/journee-portes-ouvertes-11-02-2023/",
    "https://www.upssitech.eu/mentions-legales/",
    "https://www.upssitech.eu/mobilite-a-linternational/",
    "https://www.upssitech.eu/mobilite-a-linternational-partir/",
    "https://www.upssitech.eu/mobilite_venir/",
    "https://www.upssitech.eu/ouverture-des-candidatures-sur-parcoursup-pour-cycle-preparatoire-integre-rentree-2026/",
    "https://www.upssitech.eu/ouverture-dune-voie-en-formation-initiale-sous-statut-etudiant-puis-dapprenti-en-robotique-a-la-rentree-2026/",
    "https://www.upssitech.eu/presentation/",
    "https://www.upssitech.eu/presentation/alumni/",
    "https://www.upssitech.eu/presentation/direction/",
    "https://www.upssitech.eu/presentation/vie-etudiante/",
    "https://www.upssitech.eu/wp-content/et-cache/global/et-extra-customizer-global.min.css?ver=1790170777",
    "https://www.upssitech.eu/wp-content/uploads/2023/11/UPSSITECH-SRI-LOGO-MINI.png",
    "https://www.upssitech.eu/wp-content/uploads/2023/11/UPSSITECH-STRI-LOGO-MINI-2.png",
    "https://www.upssitech.eu/wp-content/uploads/2025/02/mini_logo_CPI-1.png",
    "https://www.upssitech.eu/wp-content/uploads/2025/05/logo-UT-site.png",
    "https://www.upssitech.eu/wp-content/uploads/2026/01/FISEA2small-400x250.jpg",
    "https://www.upssitech.eu/wp-content/uploads/2026/01/Image-359x250.jpg",
    "https://www.upssitech.eu/xmlrpc.php",
]


async def async_web(debug=True):
    début = time.perf_counter()

    async with httpx.AsyncClient() as client:
        for url in URLS:
            await client.get(url)

    fin = time.perf_counter()
    temps = fin - début
    if debug:
        print(f"temps: {temps}, moyenne: {temps / len(URLS)}")
    return temps


if __name__ == "__main__":
    asyncio.run(async_web())
