# Handcentrum Putte – website

Statische, Nederlandstalige website voor Handcentrum Putte (Mechelbaan 511a, 2580 Putte). Geen backend. Wordt gehost op GitHub Pages.

## Stack
- Pure HTML (`index.html`, one-pager) + TailwindCSS v4 via de CLI (geen framework, geen JS-bundler).
- `src/input.css` = Tailwind-input + thema (kleuren, fonts). `assets/css/styles.css` = gegenereerde output (gecommit, zodat de site ook zonder build werkt).
- Taal van alle content: **Nederlands (Vlaams, "u"-vorm)**.

## Commando's
- `npm install` – eenmalig
- `npm run dev` – Tailwind watch tijdens het bewerken
- `npm run build` – geminificeerde CSS genereren (altijd doen vóór commit)
- `npm run serve` – lokaal bekijken op http://localhost:3000

## Structuur
- `index.html` – alle content/secties (hero, visie, team, werkwijze, praktisch/contact)
- `data/uren.json` – telefonische uren, door het team aanpasbaar via Pages CMS (`.pages.yml` bepaalt het formulier). Een script in `index.html` vult ze in; de uren in de HTML zijn enkel terugval. Het team commit rechtstreeks op `main`: altijd `git pull` vóór u begint.
- `data/contact.json` – telefoonnummer, afspraaklink, adres, e-mail en gegevens van Medihand/Ortho Care, op dezelfde manier aanpasbaar. Wijzigen die, pas dan ook met de hand aan: metatags en JSON-LD in `index.html`, `wachtzaal/slides.html` en de QR-code.
- `data/aanwezigheden.json` – tabel "Wie is er wanneer?" (consultatiedagen staan enkel daar, niet op de artsenkaarten). `data/meldingen.json` – tijdelijke meldingen bovenaan, met begin- en einddatum. Wijzigt de opmaak van de tabel, pas dan zowel de vaste rijen als het script in `index.html` aan.
- `assets/img/team/` – portretten (WebP, 4:5), bestandsnaam = `voornaam-achternaam.webp`
- `assets/img/operatie/` – foto's uit de operatiekamer
- `assets/img/praktijk/` – foto's van consultatie, handtherapie en bandagist
- `assets/img/logo-handcentrum-putte.png` – logo (bron slechts 141x99px; vervangen door SVG/grotere versie zodra beschikbaar)
- `images/` – **originelen**, gitignored (te zwaar). Omzetten met `scripts/optimize-images.sh`
- Statistieken: GoatCounter, dashboard op https://handcentrumputte.goatcounter.com (zonder cookies, geen persoonsgegevens, telt niet op localhost). Het telscript staat in de `<head>` van `index.html`. Een klein script onderaan `index.html` telt kliks op links met `data-afspraak`, `data-tel`, `data-mail` en `data-orthocare-tel` als events (`klik-afspraak-online`, `klik-bellen`, `klik-email`, `klik-bellen-orthocare`): geef nieuwe afspraak-/bel-/maillinks hetzelfde data-attribuut. Nieuwe pagina's (behalve `wachtzaal/`) krijgen hetzelfde script in hun `<head>`.
- Deploy: GitHub Pages "Deploy from a branch" (`main`, `/ (root)`). Er is geen CI: `assets/css/styles.css` wordt **lokaal gebouwd en gecommit**, dus altijd `npm run build` vóór `git push`. `.nojekyll` schakelt Jekyll uit.

## Conventies
- Schrijf altijd "Handcentrum Putte", niet in hoofdletters (enkel het logobeeld zelf staat in kapitalen).
- Mobile-first, semantische HTML, `alt`-teksten in het Nederlands, `loading="lazy"` op alle afbeeldingen buiten de hero, `width`/`height` instellen tegen layout shift.
- Merkkleur = teal uit het logo op de doktersjassen (`brand-*` in het thema). Achtergrond `sand`, tekst `ink`.
- Geen externe fonts/trackers (privacy/GDPR, snelheid): systeemfonts. Enige uitzondering: GoatCounter (cookieless bezoekersstatistieken, script in `<head>` van `index.html`; kliks op afspraak/bellen/e-mail als events). Niet op `wachtzaal/`.
- Foto's: max ~2000px lang, WebP kwaliteit ~82.
- Metadata: alle foto's in `assets/img/{team,operatie,praktijk}` hebben via `exiftool` Creator/Copyright "Kasper Van Lombeek" (fotograaf), titel en beschrijving. Bij nieuwe foto's opnieuw invullen (ImageMagick wist metadata bij het omzetten). De logo's hebben Handcentrum Putte (eigen logo), Medihand, Ortho Care of Dr. Bram De Wel als rechthebbende.
- Geen patiëntgegevens of formulieren; afspraken lopen via de bestaande online agenda of telefoon.

## Team (juiste functies, bron: huidige site handcentrumputte.be)
- **Dr. Katrien Cootjans** en **Dr. Nele Verhoeven** – handchirurgen (hoofdrol op de site)
- **Dr. Lukas Vanbecelaere** – orthopedist, knie en voet
- **Dr. Bram De Wel, PhD** – neuromusculair neuroloog, EMG (dinsdagnamiddag, vanaf 2027)
- **Katleen Meeûs, Elien Keirse, Margot Verfaillie, Lauren Brammer** – handtherapeuten (kinesisten, pols- en handrevalidatie; "Handtherapeut" staat zo op hun naamplaatje)
- **Karolien Voets** – bandagiste, Ortho Care
- **Sven Warpy** – verpleger, kleine ingrepen

## Praktische gegevens
- Tel. 015 34 38 61 · info@handcentrumputte.be · Ortho Care 0472 07 56 39
- Telefonisch bereikbaar ma–vr 09:00–17:00, niet op woensdagnamiddag; enkel na afspraak
- Online afspraak: https://mijn.gzazna.be/agenda/paginas/afspraakmaken.aspx
- Parking achteraan via de Leuvensebaan, ingang vooraan via de Mechelbaan
- Betaling: Bancontact, Payconiq, cash

## Open punten (TODO)
- Exacte praktijkuren (staan op de oude site enkel als afbeelding)
- Privacy/disclaimer-pagina, met vermelding van GoatCounter (bezoekersstatistieken zonder cookies)
