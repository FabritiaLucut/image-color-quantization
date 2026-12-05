import os
import math
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from skimage.metrics import structural_similarity

NIVELURI = [256, 64, 16, 8]


# ==========================================
# CALCULAREA METRICILOR
# ==========================================

def calculeaza_metrici(original, modificata):
    a = np.asarray(original.convert('RGB'), dtype=np.float64)
    b = np.asarray(modificata.convert('RGB'), dtype=np.float64)

    mse = np.mean((a - b) ** 2)

    psnr = float('inf') if mse == 0 else 10 * math.log10(255**2 / mse)

    latura = min(a.shape[:2])
    fereastra = min(7, latura if latura % 2 else latura - 1)

    ssim = structural_similarity(
        a, b,
        channel_axis=2,
        data_range=255,
        win_size=fereastra
    ) if fereastra >= 3 else float('nan')

    return mse, psnr, ssim


# ==========================================
# PROCESAREA UNEI IMAGINI
# ==========================================

def proceseaza_imagine(cale, folder_iesire):
    nume = os.path.splitext(os.path.basename(cale))[0]

    folder = os.path.join(folder_iesire, nume)
    os.makedirs(folder, exist_ok=True)

    with Image.open(cale) as sursa:
        original = sursa.convert('RGB')

    cale_orig = os.path.join(folder, 'original.png')
    original.save(cale_orig)

    kb_orig = os.path.getsize(cale_orig) / 1024

    imagini = {}

    metode = [
        ('fara_dithering', Image.Dither.NONE),
        ('cu_dithering', Image.Dither.FLOYDSTEINBERG)
    ]

    print(f'\n--- Procesare: {nume} ---')
    print(f'Imagine originala: {kb_orig:.2f} KB')

    for n in NIVELURI:

        # Generarea paletei prin algoritmul Median Cut

        paleta = original.quantize(
            colors=n,
            method=Image.Quantize.MEDIANCUT
        )

        for metoda, dither in metode:

            # Cuantizare cu sau fara Floyd-Steinberg Dithering

            img = original.quantize(
                palette=paleta,
                dither=dither
            )

            destinatie = os.path.join(
                folder,
                f'{n}_culori_{metoda}.png'
            )

            img.save(destinatie)

            kb = os.path.getsize(destinatie) / 1024

            mse, psnr, ssim = calculeaza_metrici(original, img)

            r = dict(
                KB=kb,
                MSE=mse,
                PSNR=psnr,
                SSIM=ssim
            )

            imagini[metoda, n] = (img, r)

            print(
                f'{n} culori | {metoda} | '
                f'{kb:.2f} KB | '
                f'MSE: {mse:.2f} | '
                f'PSNR: {psnr:.2f} dB | '
                f'SSIM: {ssim:.4f}'
            )

    # ==========================================
    # COMPARATIE VIZUALA
    # ==========================================

    fig = plt.figure(
        figsize=(14, 11),
        facecolor='white',
        layout='constrained'
    )

    gs = fig.add_gridspec(3, 4)

    # Imaginea originala - primul rand

    ax = fig.add_subplot(gs[0, 1:3])
    ax.imshow(original)
    ax.axis('off')
    ax.set_title(f'Original | {kb_orig:.2f} KB')

    # Randul 2 - Median Cut fara dithering
    # Randul 3 - Median Cut cu dithering

    for i, (metoda, _) in enumerate(metode):

        for j, n in enumerate(NIVELURI):

            img, r = imagini[metoda, n]

            ax = fig.add_subplot(gs[i + 1, j])

            ax.imshow(img.convert('RGB'))

            ax.set_xticks([])
            ax.set_yticks([])

            for spine in ax.spines.values():
                spine.set_visible(False)

            titlu = (
                'Median Cut'
                if i == 0
                else 'Median Cut + Floyd–Steinberg'
            )

            ax.set_title(
                f'{titlu}\n{n} culori',
                fontsize=10
            )

            ax.set_xlabel(
                f"{r['KB']:.2f} KB | "
                f"PSNR: {r['PSNR']:.2f} dB\n"
                f"MSE: {r['MSE']:.2f} | "
                f"SSIM: {r['SSIM']:.4f}",
                fontsize=9
            )

    fig.suptitle(
        f'Comparatie vizuala – {nume}',
        fontsize=17,
        fontweight='bold'
    )

    fig.savefig(
        os.path.join(folder, 'comparatie_vizuala.png'),
        dpi=180
    )

    plt.close(fig)

    # ==========================================
    # GRAFICE COMPARATIVE
    # ==========================================

    fig, axes = plt.subplots(
        2, 2,
        figsize=(11, 8),
        layout='constrained'
    )

    for ax, cheie, titlu in zip(
        axes.flat,
        ['KB', 'PSNR', 'MSE', 'SSIM'],
        ['Dimensiune (KB)', 'PSNR (dB)', 'MSE', 'SSIM']
    ):

        for metoda, _ in metode:

            valori = [
                imagini[metoda, n][1][cheie]
                for n in NIVELURI
            ]

            valori = [
                v if math.isfinite(v) else np.nan
                for v in valori
            ]

            ax.plot(
                [str(n) for n in NIVELURI],
                valori,
                marker='o',
                label=(
                    'Fara dithering'
                    if metoda == 'fara_dithering'
                    else 'Cu dithering'
                )
            )

        ax.set_title(titlu)
        ax.set_xlabel('Numar de culori')
        ax.grid(alpha=0.25)
        ax.legend()

    fig.suptitle(
        f'Analiza indicatorilor – {nume}',
        fontsize=16
    )

    fig.savefig(
        os.path.join(folder, 'grafice_comparative.png'),
        dpi=180
    )

    plt.close(fig)


# ==========================================
# PROCESAREA TUTUROR IMAGINILOR
# ==========================================

def proceseaza_tot_folderul(
    folder_intrare='imagini',
    folder_iesire='rezultate_noi'
):

    if not os.path.isdir(folder_intrare):
        print(
            f'Folderul {os.path.abspath(folder_intrare)} '
            f'nu exista.'
        )
        return

    os.makedirs(folder_iesire, exist_ok=True)

    extensii = (
        '.jpg',
        '.jpeg',
        '.png',
        '.bmp',
        '.webp'
    )

    fisiere = [
        f for f in sorted(os.listdir(folder_intrare))
        if f.lower().endswith(extensii)
        and os.path.isfile(os.path.join(folder_intrare, f))
    ]

    if not fisiere:
        print('Nu au fost gasite imagini.')
        return

    print(f'Am gasit {len(fisiere)} imagini.')

    for fisier in fisiere:
        cale = os.path.join(folder_intrare, fisier)
        proceseaza_imagine(cale, folder_iesire)

    print(
        f'\nGata! Rezultatele au fost salvate in: '
        f'{os.path.abspath(folder_iesire)}'
    )


if __name__ == '__main__':
    proceseaza_tot_folderul()