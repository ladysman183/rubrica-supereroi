#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rubrica Supereroi - unisce le rubriche, toglie i doppioni sicuri e mette
un'icona ai contatti che non hanno una foto.

Uso:   python3 rubrica.py iCloud.vcf Gmail.vcf
Crea:  Rubrica_a_pezzi/    (Parte_01.vcf, Parte_02.vcf... da importare in ordine)
       Rubrica_nuova.vcf   (tutto in un file solo)
       Da_controllare.txt  (doppioni dubbi: decidi tu)

Lavora solo sul tuo computer: non manda niente su internet.
Non modifica mai i file originali. Non serve installare nulla oltre a Python 3.
"""
import argparse, base64, collections, hashlib, os, re, sys

QUI = os.path.dirname(os.path.abspath(__file__))
PESO_MASSIMO = 2300000  # byte per ogni parte: iCloud puo' rifiutare i file grandi
PRIMA_PARTE = 20         # la prima parte e' piccola: serve da prova
UNICI = ("BDAY", "ORG", "TITLE", "NICKNAME")


def nome_campo(riga):
    return re.sub(r"^[Ii][Tt][Ee][Mm]\d+\.", "", re.split(r"[:;]", riga)[0]).upper()


def valore(riga):
    return riga.split(":", 1)[1] if ":" in riga else ""


def numero(v):
    """Chiave per confrontare i numeri: 347-111 2222, +39 3471112222 e 0039347... sono uguali."""
    n = re.sub(r"[^\d+*#]", "", v)
    if n.startswith("00"):
        n = "+" + n[2:]
    if n.startswith("+39"):
        n = n[3:]
    elif re.match(r"39\d{9,10}$", n) and len(n) == 12:
        n = n[2:]
    return n


class Contatto:
    def __init__(self, righe):
        self.righe = righe
        prendi = lambda c: [valore(r) for r in righe if nome_campo(r) == c]
        self.nome = (prendi("FN") or [""])[0].replace("\\,", ",").strip()
        self.org = (prendi("ORG") or [""])[0].replace("\\,", ",").strip("; ")
        self.numeri = {numero(v) for v in prendi("TEL") if numero(v)}
        self.email = {v.strip().lower() for v in prendi("EMAIL")}
        self.foto = bool(prendi("PHOTO"))
        self.titolo = self.nome or self.org

    def chiave_nome(self):
        return " ".join(sorted(re.findall(r"\w+", self.titolo.lower())))


def leggi(percorso):
    with open(percorso, "rb") as f:
        testo = f.read().decode("utf-8-sig", "replace").replace("\r\n", "\n")
    testo = re.sub(r"\n[ \t]", "", testo)
    schede = re.findall(r"BEGIN:VCARD\n(.*?)\nEND:VCARD", testo, re.S | re.I)
    if not schede:
        sys.exit("ERRORE: in %s non ci sono contatti (serve un file .vcf)" % percorso)
    return [Contatto(s.split("\n")) for s in schede]


def stesso_nome(a, b):
    x, y = set(a.chiave_nome().split()), set(b.chiave_nome().split())
    return bool(x and y) and (x <= y or y <= x)


def trova_doppioni(contatti):
    """Unisce solo i casi sicuri: stesso numero (o email) E nome compatibile."""
    padre = list(range(len(contatti)))

    def capo(i):
        while padre[i] != i:
            i = padre[i]
        return i

    dubbi, visti = [], collections.defaultdict(list)
    for i, c in enumerate(contatti):
        for k in list(c.numeri) + (["@" + e for e in c.email] if not c.numeri else []):
            visti[k].append(i)
        if not c.numeri and not c.email and c.titolo:
            visti["n:" + c.chiave_nome()].append(i)
    for k, lista in visti.items():
        for j in lista[1:]:
            a, b = contatti[lista[0]], contatti[j]
            if stesso_nome(a, b):
                x, y = capo(lista[0]), capo(j)
                padre[max(x, y)] = min(x, y)
            else:
                dubbi.append((k.lstrip("@"), a.titolo or "(senza nome)", b.titolo or "(senza nome)"))
    gruppi = collections.OrderedDict()
    for i, c in enumerate(contatti):
        gruppi.setdefault(capo(i), []).append(c)
    return list(gruppi.values()), dubbi


def blocchi(c):
    """Tiene insieme le righe item1.TEL + item1.X-ABLabel."""
    out, idx = [], {}
    for r in c.righe:
        m = re.match(r"([Ii]tem\d+)\.(.*)", r)
        if m:
            if m.group(1) not in idx:
                idx[m.group(1)] = len(out)
                out.append([])
            out[idx[m.group(1)]].append(m.group(2))
        else:
            out.append([r])
    return out


def unisci(gruppo):
    gruppo = sorted(gruppo, key=lambda c: (-len(c.titolo), not c.foto))
    out, visti, note, foto, unici = [], set(), [], False, {}
    for n, c in enumerate(gruppo):
        for b in blocchi(c):
            campo, v = nome_campo(b[0]), valore(b[0])
            if campo in ("PRODID", "UID", "REV"):
                continue
            if campo in ("VERSION", "N", "FN"):
                if n == 0:
                    out.append(b)
            elif campo == "PHOTO":
                if not foto:
                    out.append(b)
                    foto = True
            elif campo == "NOTE":
                if v.strip() and v not in note:
                    note.append(v)
            elif campo in UNICI:
                if campo not in unici:
                    unici[campo] = v
                    out.append(b)
                elif v != unici[campo] and v.strip("; ") not in note:
                    note.append(v.strip("; "))
            else:
                k = (campo, numero(v) if campo == "TEL" else v.strip().lower() or b[0])
                if k not in visti:
                    visti.add(k)
                    out.append(b)
    if note:
        out.append(["NOTE:" + "\\n".join(note)])
    return out, foto, gruppo[0]


def leggi_regole():
    regole = []
    with open(os.path.join(QUI, "regole.txt"), encoding="utf-8") as f:
        for r in f:
            r = r.strip()
            if r and not r.startswith("#") and "=" in r:
                parole, cartella = r.split("=", 1)
                for p in parole.split(","):
                    if p.strip():
                        regole.append((p.strip().lower(), cartella.strip()))
    return regole


def leggi_nomi(file):
    p = os.path.join(QUI, file)
    if not os.path.exists(p):
        return set()
    with open(p, encoding="utf-8") as f:
        return {x.strip().lower() for r in f if not r.startswith("#") for x in r.split(",") if x.strip()}


class Icone:
    def __init__(self, cartella):
        self.base, self.usi, self.cache = cartella, collections.Counter(), {}

    def file(self, categoria):
        if categoria not in self.cache:
            d = os.path.join(self.base, categoria)
            self.cache[categoria] = sorted(
                os.path.join(d, f) for f in (os.listdir(d) if os.path.isdir(d) else [])
                if f.lower().endswith((".jpg", ".jpeg")))
        return self.cache[categoria]

    def scegli(self, categoria):
        lista = self.file(categoria)
        if not lista:
            return None
        f = min(lista, key=lambda x: (self.usi[x], hashlib.md5(x.encode()).hexdigest()))
        self.usi[f] += 1
        with open(f, "rb") as h:
            return base64.b64encode(h.read()).decode()


def categoria(c, regole, uomini, donne):
    testo = " " + (c.nome + " " + c.org).lower() + " "
    for parola, cartella in regole:
        if re.search(r"(?<![^\W_])" + re.escape(parola) + (r"(?![^\W_])" if len(parola) <= 3 else ""), testo):
            return cartella
    p = re.findall(r"[^\W\d_]{2,}", c.titolo.lower())
    if not p:
        return "persone_uomo"
    if p[0] in donne:
        return "persone_donna"
    if p[0] in uomini:
        return "persone_uomo"
    return "persone_donna" if p[0].endswith("a") else "persone_uomo"


def piega(r):
    if len(r.encode()) <= 75:
        return r
    out, cur, n = [], [], 0
    for ch in r:
        k = len(ch.encode())
        if n + k > 74:
            out.append("".join(cur))
            cur, n = [], 0
        cur.append(ch)
        n += k
    return "\r\n ".join(out + ["".join(cur)])


def campo_vcard(v):
    return v.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")


def metti_nome(bl, c):
    """iCloud vuole un nome in ogni scheda: se manca usa ditta, email o numero."""
    if any(nome_campo(b[0]) == "FN" and valore(b[0]).strip() for b in bl):
        return bl
    n = campo_vcard(c.titolo or (sorted(c.email) + sorted(c.numeri) + ["Senza nome"])[0])
    bl = [b for b in bl if nome_campo(b[0]) != "FN"]
    if not any(nome_campo(b[0]) == "N" for b in bl):
        bl.insert(1, ["N:;%s;;;" % n])
    bl.insert(2, ["FN:" + n])
    return bl


def dividi(schede, cartella):
    """Scrive la rubrica in file piccoli, da importare uno alla volta."""
    os.makedirs(cartella, exist_ok=True)
    for f in os.listdir(cartella):
        if re.match(r"Parte_\d+\.vcf$", f):
            os.remove(os.path.join(cartella, f))
    parti, peso = [[]], 0
    for i, s in enumerate(schede):
        n = len(s.encode("utf-8")) + 2
        if parti[-1] and (i == PRIMA_PARTE or peso + n > PESO_MASSIMO):
            parti.append([])
            peso = 0
        parti[-1].append(s)
        peso += n
    totale, righe = 0, []
    for i, p in enumerate(parti, 1):
        nome = "Parte_%02d.vcf" % i
        with open(os.path.join(cartella, nome), "wb") as f:
            f.write(("\r\n".join(p) + "\r\n").encode("utf-8"))
        totale += len(p)
        righe.append("%s   %4d contatti   totale %4d" % (nome, len(p), totale))
    with open(os.path.join(cartella, "Totali.txt"), "w", encoding="utf-8") as f:
        f.write("Importa una parte alla volta, in ordine, MAI due volte la stessa.\n"
                "Dopo ogni parte controlla il totale su iCloud\n"
                "(+1 se hai tenuto la tua scheda).\n\n" + "\n".join(righe) + "\n")
    return righe


def main():
    a = argparse.ArgumentParser(description="Unisce le rubriche .vcf e aggiunge le icone")
    a.add_argument("file", nargs="+", help="uno o piu' file .vcf esportati")
    a.add_argument("-o", "--uscita", default="Rubrica_nuova.vcf")
    a.add_argument("--icone", default=os.path.join(QUI, "icone"))
    a.add_argument("--senza-icone", action="store_true", help="unisce soltanto")
    o = a.parse_args()
    if os.path.abspath(o.uscita) in [os.path.abspath(f) for f in o.file]:
        sys.exit("ERRORE: il file di uscita non puo' essere uno degli originali")
    contatti = [c for f in o.file for c in leggi(f)]
    gruppi, dubbi = trova_doppioni(contatti)
    regole, uomini, donne = leggi_regole(), leggi_nomi("nomi_uomo.txt"), leggi_nomi("nomi_donna.txt")
    icone, tenute, nuove, schede = Icone(o.icone), 0, 0, []
    for g in gruppi:
        bl, foto, capo = unisci(g)
        bl = metti_nome(bl, capo)
        if foto:
            tenute += 1
        elif not o.senza_icone:
            img = icone.scegli(categoria(capo, regole, uomini, donne))
            if img:
                bl.append(["PHOTO;ENCODING=b;TYPE=JPEG:" + img])
                nuove += 1
        righe, k = ["BEGIN:VCARD"], 0
        for b in bl:
            if len(b) > 1:
                k += 1
                righe += ["item%d.%s" % (k, x) for x in b]
            else:
                righe.append(b[0])
        schede.append("\r\n".join(piega(r) for r in righe + ["END:VCARD"]))
    with open(o.uscita, "wb") as f:
        f.write(("\r\n".join(schede) + "\r\n").encode("utf-8"))
    controllo = {n for c in leggi(o.uscita) for n in c.numeri}
    persi = {n for c in contatti for n in c.numeri} - controllo
    if persi:
        sys.exit("ERRORE: mancano %d numeri nel file nuovo, NON importarlo." % len(persi))
    cartella = os.path.join(os.path.dirname(os.path.abspath(o.uscita)), "Rubrica_a_pezzi")
    righe = dividi(schede, cartella)
    pezzi = [c for i in range(len(righe)) for c in leggi(os.path.join(cartella, "Parte_%02d.vcf" % (i + 1)))]
    if len(pezzi) != len(schede) or {n for c in contatti for n in c.numeri} - {n for c in pezzi for n in c.numeri}:
        sys.exit("ERRORE: le parti non tornano, NON importarle.")
    with open("Da_controllare.txt", "w", encoding="utf-8") as f:
        f.write("Stesso numero o email, ma nomi diversi: decidi tu.\n\n")
        f.writelines("%s: %s  /  %s\n" % d for d in dubbi)
    print("Contatti letti:      %d" % len(contatti))
    print("Doppioni uniti:      %d" % (len(contatti) - len(gruppi)))
    print("Contatti finali:     %d" % len(gruppi))
    print("Foto tue mantenute:  %d" % tenute)
    print("Icone aggiunte:      %d" % nuove)
    print("Dubbi da guardare:   %d  (Da_controllare.txt)" % len(dubbi))
    print("Numeri persi:        0")
    print("\nPronto: cartella Rubrica_a_pezzi, da importare in quest'ordine\n")
    print("\n".join(righe))


if __name__ == "__main__":
    main()
