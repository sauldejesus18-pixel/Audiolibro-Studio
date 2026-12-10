import asyncio
import os
import re
import fitz  # PyMuPDF
import edge_tts

# Configurazione Voci Esclusivamente Italiane (it-IT Neural)
VOCI_ITALIANE = {
    "1": ("it-IT-GiuseppeNeural", "Giuseppe (Italiano - Maschile Narrativo)", "-3Hz", "-5%"),
    "2": ("it-IT-IsabellaNeural", "Isabella (Italiano - Femminile Espressiva)", "-2Hz", "-4%"),
    "3": ("it-IT-ElsaNeural", "Elsa (Italiano - Femminile Chiara)", "+0Hz", "-3%"),
    "4": ("it-IT-DiegoNeural", "Diego (Italiano - Maschile Intenso)", "-4Hz", "-5%"),
}

def estrai_e_pulisci_pdf(percorso_pdf: str) -> str:
    """Estrae il testo dal PDF rimuovendo margini (header/footer) e riunendo parole spezzate."""
    doc = fitz.open(percorso_pdf)
    pagine_pulite = []

    print(f"Analisi di {len(doc)} pagine in corso...")

    for pagina in doc:
        rettangolo = pagina.rect
        altezza = rettangolo.height
        area_contenuto = fitz.Rect(0, altezza * 0.08, rettangolo.width, altezza * 0.92)
        testo = pagina.get_text("text", clip=area_contenuto)

        testo = re.sub(r'(\w+)-\n(\w+)', r'\1\2', testo)
        testo = re.sub(r'(?<!\n)\n(?!\n)', ' ', testo)
        testo = re.sub(r' +', ' ', testo)
        pagine_pulite.append(testo.strip())

    return "\n\n".join(pagine_pulite)

def analizza_prosodia_frasi(testo: str, pitch_base: str, rate_base: str):
    """Applica enfasi dinamica (tono e velocità) in base a punteggiatura e dialoghi."""
    testo = testo.replace("...", "… ")
    paragrafi = [p.strip() for p in testo.split("\n\n") if p.strip()]
    segmenti = []

    base_hz = int(pitch_base.replace("Hz", ""))
    base_pct = int(rate_base.replace("%", ""))

    for paragrafo in paragrafi:
        frasi = re.split(r'(?<=[.!?…])\s+', paragrafo)
        for frase in frasi:
            frase = frase.strip()
            if not frase:
                continue

            pitch_delta = base_hz
            rate_delta = base_pct

            if any(q in frase for q in ['«', '»', '"', '“', '”']):
                pitch_delta += 2
                rate_delta += 2

            if frase.endswith("?"):
                pitch_delta += 3
                rate_delta -= 2
            elif frase.endswith("!"):
                pitch_delta += 4
                rate_delta += 3
            elif frase.endswith("…"):
                pitch_delta -= 2
                rate_delta -= 6

            segmenti.append((frase, f"{pitch_delta:+d}Hz", f"{rate_delta:+d}%"))

    return segmenti

async def genera_audiolibro_espressivo(testo: str, output_mp3: str, voce: str, pitch_base: str, rate_base: str):
    """Genera un file MP3 offline ascoltabile anche a schermo bloccato."""
    segmenti = analizza_prosodia_frasi(testo, pitch_base, rate_base)
    totale = len(segmenti)
    print(f"Generazione espressiva di {totale} segmenti vocali con {voce}...")

    with open(output_mp3, "wb") as file_finale:
        for i, (frase, pitch, rate) in enumerate(segmenti, 1):
            comunicatore = edge_tts.Communicate(
                text=frase,
                voice=voce,
                pitch=pitch,
                rate=rate
            )
            async for chunk in comunicatore.stream():
                if chunk["type"] == "audio":
                    file_finale.write(chunk["data"])

            if i % 10 == 0 or i == totale:
                print(f"Progresso: {i}/{totale} frasi elaborate")

    print(f"✅ Audiolibro salvato in: {output_mp3}")

def main():
    print("=== AUDIOLIBRO STUDIO (EDIZIONE ITALIANA ESPRESSIVA) ===")
    percorso_pdf = input("Inserisci il percorso del file PDF (es. libro.pdf): ").strip().strip('"')

    if not os.path.exists(percorso_pdf):
        print("❌ File non trovato.")
        return

    print("\nScegli la voce narrante italiana:")
    for k, (_, desc, _, _) in VOCI_ITALIANE.items():
        print(f"{k}. {desc}")

    scelta = input("Seleziona un numero (default 1): ").strip() or "1"
    voce, _, pitch_base, rate_base = VOCI_ITALIANE.get(scelta, VOCI_ITALIANE["1"])

    nome_base = os.path.splitext(os.path.basename(percorso_pdf))[0]
    output_mp3 = f"{nome_base}_audiolibro.mp3"

    testo_pulito = estrai_e_pulisci_pdf(percorso_pdf)
    if not testo_pulito.strip():
        print("❌ Nessun testo selezionabile trovato nel PDF.")
        return

    asyncio.run(genera_audiolibro_espressivo(testo_pulito, output_mp3, voce, pitch_base, rate_base))

if __name__ == "__main__":
    main()
