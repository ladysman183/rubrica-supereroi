# 📱 Rubrica Supereroi per iPhone

![Rubrica prima e dopo](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/rubrica.gif)

La rubrica del telefono piena di doppioni e cerchietti grigi? Questo script gratuito:

- unisce più rubriche (iCloud, Gmail...) in **una sola**
- toglie i **doppioni sicuri** e ti segnala quelli dubbi
- mette un **personaggio** a chi non ha la foto: idraulico, pizzaiolo, medico, amici...
- **non tocca le foto che hai già**

Lavora solo sul tuo computer: **i tuoi contatti non vengono mandati da nessuna parte**.

## 🎭 Le icone (890, gratis)

### 👉 [Apri la galleria e scegline una](galleria/README.md)

Te ne serve **una sola**? Non devi scaricare tutto: nella galleria tocca l'icona, tieni premuto e scegli **Salva in Foto**. Poi **Contatti > Modifica > Aggiungi foto**.

**[🚜 Contadini](galleria/contadini.md)**

[![🚜 Contadini](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/icone_contadini.jpg)](galleria/contadini.md)

**[😂 Solo un pelato può capire](galleria/pelati.md)**

[![😂 Solo un pelato può capire](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/icone_pelati.jpg)](galleria/pelati.md)

**[🛠️ Colleghi distrutti](galleria/colleghi.md)**

[![🛠️ Colleghi distrutti](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/icone_colleghi.jpg)](galleria/colleghi.md)

**[🦸 Amici e parenti](galleria/persone.md)**

[![🦸 Amici e parenti](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/icone_persone.jpg)](galleria/persone.md)

**[👷 Mestieri e attività](galleria/mestieri.md)**

[![👷 Mestieri e attività](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/icone_mestieri.jpg)](galleria/mestieri.md)

[![👷 Altri mestieri](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@27ea9a399967454aac586ce7c53a927cd04505cc/passi/icone_mestieri_nuovi.jpg)](galleria/mestieri.md)

**[🩺 Medici e infermieri](galleria/medici.md)**

[![🩺 Medici e infermieri](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@27ea9a399967454aac586ce7c53a927cd04505cc/passi/icone_medici.jpg)](galleria/medici.md)

**[🛵 Rider](galleria/rider.md)**

[![🛵 Rider](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@27ea9a399967454aac586ce7c53a927cd04505cc/passi/icone_rider.jpg)](galleria/rider.md)

**[📦 Corrieri](galleria/corrieri.md)**

[![📦 Corrieri](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@27ea9a399967454aac586ce7c53a927cd04505cc/passi/icone_corrieri.jpg)](galleria/corrieri.md)

## Cosa serve

- Un iPhone con i contatti su iCloud
- Un computer (Mac, Windows o Linux) con **Python 3**. Non serve installare altro.

## 1. Scarica questo progetto

Pulsante verde **Code > Download ZIP**, poi apri lo ZIP.

## 2. Esporta i contatti

![Elenchi](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/1_elenchi.jpg)

![Esporta](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/2_esporta.jpg)

**iPhone:** app Contatti > **Elenchi** > tieni premuto su "Tutti (iCloud)" > **Esporta**. Lascia attive le **Foto** e scegli *Salva su File*. Ripeti per Gmail, se c'è, e manda i file al computer.

**Google:** da computer apri contacts.google.com > **Esporta** > **vCard**.

![Copia di sicurezza](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/3_copia_di_sicurezza.jpg)

> ⚠️ **Conserva questi file originali.** Sono la tua copia di sicurezza.

## 3. Lancia lo script

Metti i file `.vcf` nella cartella del progetto, apri lì il Terminale e scrivi:

```bash
python3 rubrica.py iCloud.vcf Gmail.vcf
```

Su Windows usa `py` al posto di `python3`. Vuoi provarlo prima? Usa i contatti finti:

```bash
python3 rubrica.py esempio/iCloud.vcf esempio/Gmail.vcf
```

![Comando](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/4_comando.jpg)

Trovi:

- `Rubrica_a_pezzi/`: **questa è da importare**. Dentro c'è `Totali.txt` con i numeri da controllare
- `Da_controllare.txt`: stesso numero ma nomi diversi, decidi tu
- `Rubrica_nuova.vcf`: la stessa rubrica in un file solo

Solo unire, senza icone: aggiungi `--senza-icone`.

## 4. Svuota iCloud

> 🛑 **Fallo solo dopo aver salvato la copia di sicurezza.**

![Svuota iCloud](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/5_svuota_icloud.jpg)

1. Sull'iPhone spegni i contatti di Gmail: Impostazioni > App > Contatti > Account Contatti > Gmail. Su Google restano salvati.
2. Se hai un Mac, togli la spunta a Contatti nelle impostazioni iCloud del Mac. La rimetti alla fine.
3. Da computer apri **icloud.com/contacts** e seleziona tutti i contatti.
4. Togli la selezione alla **tua scheda** (⌘ o Ctrl + clic), poi elimina gli altri.

## 5. Importa la rubrica, una parte alla volta

![Importa](https://cdn.jsdelivr.net/gh/ladysman183/rubrica-supereroi@3c8dcadee723638129a4d07fdea6cad9ac2a59a9/passi/6_importa.jpg)

1. Premi il **+** accanto a Modifica > **Importa contatto** e scegli `Parte_01.vcf`.
2. Aspetta e controlla il numero accanto a "Tutti i contatti": deve essere quello di `Totali.txt`, **più 1** per la tua scheda.
3. Torna? Passa a `Parte_02.vcf`, poi `Parte_03.vcf` e così via, **in ordine**.
4. Alla fine elimina la copia della tua scheda, quella senza la scritta "io".
5. Controlla i Preferiti, le suonerie e i contatti di emergenza.

> 💡 **Perché a pezzi?** Con quasi 900 contatti in un file solo da 26 MB iCloud mi ha dato errore. Divisi in file da circa 2 MB sono entrati tutti.

> ⚠️ **Mai importare due volte la stessa parte**: a me è successo e mi sono trovato 48 doppioni. Segnati quelle fatte. Se capita, elimina le copie da icloud.com: "Cerca i duplicati" del Mac può metterci ore o restare bloccato.

Qualcosa è andato storto? Importa allo stesso modo i file originali.

## 6. Cambia le icone

- `regole.txt`: scegli quale parola porta a quale icona, per esempio `idraulic = idraulico`
- `icone/`: aggiungi i tuoi `.jpg` quadrati (300x300 va benissimo) nella cartella giusta
- `nomi_uomo.txt` e `nomi_donna.txt`: correggi i nomi che lo script sbaglia

Per crearne altre con l'IA:

> Crea un'immagine orizzontale 5:4 divisa in una griglia di 20 riquadri quadrati uguali (5 colonne x 4 righe). Stile 3D cartoon lucido. In ogni riquadro il busto di un supereroe originale e inventato che rappresenta un mestiere, con il suo oggetto ben visibile. Sfondo a tinta accesa diverso in ogni riquadro. Nessun personaggio esistente, nessun testo, nessun logo, nessun bordo.

## Note

- Le icone sono state create con l'intelligenza artificiale (Google Gemini).
- Il codice è libero, licenza MIT. Usalo a tuo rischio e tieni sempre una copia dei contatti.

---

Ti è piaciuto? ⭐ Lascia una stella e seguimi: [linktr.ee/ladysman183](https://linktr.ee/ladysman183)
