"""Impressum und Datenschutzerklärung. Die Angaben zum Betreiber kommen aus Umgebungsvariablen
(auf Render eintragen): LEGAL_NAME, LEGAL_ADDRESS, LEGAL_EMAIL, optional LEGAL_PHONE."""
import html
import os

TODO = '<span class="todo">[bitte eintragen]</span>'


DEFAULTS = {
    "LEGAL_NAME": "Matic Lojak",
    "LEGAL_ADDRESS": "St. Jakobs-Strasse 151\n4052 Basel\nSchweiz",
    "LEGAL_EMAIL": "matic.lojak@icloud.com",
}


def _v(name: str) -> str:
    val = (os.getenv(name) or DEFAULTS.get(name, "")).strip()
    if not val:
        return TODO
    return html.escape(val).replace("\n", "<br>")


def _page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – Lumora</title>
<style>
  :root {{ color-scheme: dark; }}
  body {{ margin:0; min-height:100vh; background:radial-gradient(circle at 20% 10%,#2a1b6b 0,transparent 40%),radial-gradient(circle at 85% 80%,#0b5a7a 0,transparent 40%),#07071a;
    color:#eef0ff; font:16px/1.65 Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; -webkit-font-smoothing:antialiased; }}
  main {{ max-width:780px; margin:0 auto; padding:34px 18px 60px; }}
  .card {{ background:linear-gradient(135deg,rgba(255,255,255,.18),rgba(255,255,255,0) 40%),rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.17);
    border-radius:28px; padding:30px 28px; -webkit-backdrop-filter:blur(26px); backdrop-filter:blur(26px);
    box-shadow:inset 0 1px 0 rgba(255,255,255,.4),0 20px 60px rgba(0,0,0,.4); }}
  a {{ color:#67e8f9; }} h1 {{ margin:0 0 6px; font-size:34px; letter-spacing:-.03em; }}
  h2 {{ margin:28px 0 6px; font-size:19px; color:#c4b5fd; }} p, li {{ color:#d6d9f5; }} ul {{ padding-left:22px; }}
  .top {{ display:flex; gap:16px; flex-wrap:wrap; margin-bottom:18px; font-size:15px; }}
  .todo {{ background:#f59e0b; color:#1a1200; border-radius:6px; padding:0 6px; font-weight:700; }}
  small {{ color:#9a9cc4; }}
</style></head><body><main>
<div class="top"><a href="/">← Zurück zu Lumora</a><a href="/impressum">Impressum</a><a href="/datenschutz">Datenschutz</a><a href="/agb">Nutzungsbedingungen</a></div>
<div class="card">{body}</div></main></body></html>"""


def impressum() -> str:
    phone = (os.getenv("LEGAL_PHONE") or "").strip()
    return _page("Impressum", f"""
<h1>Impressum</h1>
<h2>Angaben zum Betreiber</h2>
<p>{_v("LEGAL_NAME")}<br>{_v("LEGAL_ADDRESS")}</p>
<h2>Kontakt</h2>
<p>E-Mail: {_v("LEGAL_EMAIL")}{("<br>Telefon: " + html.escape(phone)) if phone else ""}</p>
<h2>Haftung für KI-Antworten</h2>
<p>Lumora ist ein Chat mit künstlicher Intelligenz. Die Antworten werden automatisch erzeugt und können falsch oder unvollständig sein.
Sie ersetzen keine Beratung durch Ärztinnen, Ärzte, Anwältinnen, Anwälte oder andere Fachleute.</p>
<h2>Haftung für Links</h2>
<p>Für Inhalte externer Seiten, auf die verlinkt wird, sind allein deren Betreiber verantwortlich.</p>
""")


def datenschutz() -> str:
    return _page("Datenschutz", f"""
<h1>Datenschutzerklärung</h1>
<small>Stand: Dezember 2026</small>
<h2>1. Verantwortlicher</h2>
<p>{_v("LEGAL_NAME")}, {_v("LEGAL_ADDRESS")}<br>E-Mail: {_v("LEGAL_EMAIL")}</p>

<h2>2. Welche Daten wir verarbeiten</h2>
<ul>
<li><b>Konto:</b> Benutzername und Passwort. Das Passwort wird nur als Hash (scrypt) gespeichert, nie im Klartext.</li>
<li><b>Chats:</b> Deine Nachrichten und die Antworten der KI, damit du deine Gespräche später wieder öffnen kannst. Bilder, die du anhängst, werden nur zur Beantwortung an die KI gesendet und nicht dauerhaft gespeichert.</li>
<li><b>Nutzung:</b> Wie viele Tokens du heute verbraucht hast (für das Gratis-Limit).</li>
<li><b>Abo:</b> Ob und bis wann du Pro hast, sowie Kennungen bei Stripe. Kartendaten erhalten wir nicht, sie liegen allein bei Stripe.</li>
<li><b>Support:</b> Nachrichten, die du an den Support schickst, und die Antworten.</li>
<li><b>Server-Protokolle:</b> Beim Aufruf der Seite verarbeitet der Hoster technisch notwendige Daten wie die IP-Adresse.</li>
</ul>

<h2>3. Zwecke und Rechtsgrundlagen</h2>
<p>Wir verarbeiten die Daten, um Lumora bereitzustellen, dein Konto zu führen und Zahlungen abzuwickeln (Vertragserfüllung),
sowie für Sicherheit und Missbrauchsschutz, zum Beispiel Sperre nach mehreren falschen Anmeldungen (berechtigtes Interesse).
Es gilt das Schweizer Datenschutzgesetz (DSG). Für Nutzerinnen und Nutzer in der EU gilt zusätzlich, soweit anwendbar, die DSGVO (Art. 6 Abs. 1 lit. b und f).
Die notwendigen Cookies setzen wir, weil der Dienst sonst nicht funktioniert.</p>

<h2>4. Empfänger und Dienstleister</h2>
<ul>
<li><b>Render</b> (Hosting der Webseite).</li>
<li><b>Neon</b> (Datenbank, in der Konten und Chats gespeichert sind).</li>
<li><b>Google</b> (KI-Modell „Gemini“ im Gratis-Plan): Deine Nachrichten werden zur Beantwortung an Google gesendet. Bitte beachte die Datenschutzbedingungen von Google.</li>
<li><b>Anthropic</b> (KI-Modell „Claude“ im Pro-Plan): Deine Nachrichten werden zur Beantwortung an Anthropic gesendet.</li>
<li><b>Stripe</b> (Zahlungsabwicklung für Pro).</li>
<li><b>UptimeRobot</b> ruft die Seite regelmäßig ab, um sie wach zu halten. Dabei werden keine Nutzerdaten übermittelt.</li>
</ul>
<p>Einige dieser Anbieter sitzen in den USA oder anderen Ländern außerhalb der Schweiz und der EU. Die Übermittlung stützt sich auf Standardvertragsklauseln oder auf das Data Privacy Framework (Schweiz–USA bzw. EU–USA), soweit der Anbieter dort zertifiziert ist.</p>
<p><b>Bitte gib in den Chat keine sensiblen Daten ein</b> (zum Beispiel Gesundheitsdaten, Passwörter oder Ausweisnummern).</p>

<h2>5. Cookies und Speicher im Browser</h2>
<ul>
<li><code>lumora_session</code>: hält dich angemeldet (bis zu 30 Tage).</li>
<li><code>lumora_consent</code>: merkt sich deine Zustimmung (1 Jahr).</li>
<li>Lokaler Speicher deines Browsers: Sprache, Design, Modellwahl und Zustimmung.</li>
</ul>
<p>Es gibt keine Werbe- oder Tracking-Cookies. Bei der Bezahlung setzt Stripe auf seiner eigenen Seite eigene Cookies.</p>

<h2>6. Speicherdauer</h2>
<p>Konto- und Chatdaten bleiben, bis das Konto gelöscht wird. Du kannst dein Konto jederzeit selbst löschen (Konto → Konto löschen), dann werden Chats und Kontodaten entfernt. Abrechnungsdaten bewahren wir, soweit Aufbewahrungspflichten das verlangen.</p>

<h2>7. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch.
Schreibe dazu an {_v("LEGAL_EMAIL")}. Du kannst dich außerdem bei der Aufsichtsbehörde beschweren, in der Schweiz beim Eidgenössischen Datenschutz- und Öffentlichkeitsbeauftragten (EDÖB).</p>

<h2>8. Änderungen</h2>
<p>Wir passen diese Erklärung an, wenn sich Lumora ändert. Es gilt die jeweils hier veröffentlichte Fassung.</p>
""")


def agb() -> str:
    return _page("Nutzungsbedingungen", f"""
<h1>Nutzungsbedingungen</h1>
<small>Stand: Dezember 2026</small>
<h2>1. Anbieter</h2>
<p>{_v("LEGAL_NAME")}, {_v("LEGAL_ADDRESS")}<br>E-Mail: {_v("LEGAL_EMAIL")}</p>

<h2>2. Leistung</h2>
<p>Lumora ist ein Chat mit künstlicher Intelligenz. Es gibt einen kostenlosen Plan mit einem Tageslimit und ein kostenpflichtiges Abo „Pro“ mit stärkerer KI und ohne dieses Limit.
Funktionen, Modelle und Limits können sich ändern. Wir bemühen uns um eine hohe Verfügbarkeit, können sie aber nicht garantieren.</p>

<h2>3. Hinweis zur KI</h2>
<p>Du chattest mit einer KI, nicht mit einem Menschen (ausgenommen die Support-Nachrichten, die ein Mensch beantwortet). Die Antworten können falsch, unvollständig oder veraltet sein.
Prüfe wichtige Angaben selbst. Lumora gibt keine Rechts-, Medizin- oder Finanzberatung.</p>

<h2>4. Konto und Mindestalter</h2>
<p>Du musst mindestens 11 Jahre alt sein. Bist du unter 16, brauchst du die Erlaubnis deiner Eltern. Du bist für dein Passwort verantwortlich und gibst es nicht weiter.
Du kannst dein Konto jederzeit selbst löschen (Konto → Konto löschen).</p>

<h2>5. Erlaubte Nutzung</h2>
<p>Nicht erlaubt sind insbesondere: rechtswidrige Inhalte, Belästigung, Betrug, das Umgehen von Limits, automatisierte Massenabfragen und Angriffe auf den Dienst.
Bei Verstößen können wir ein Konto sperren oder löschen.</p>

<h2>6. Pro-Abo, Preis und Zahlung</h2>
<ul>
<li>Der Preis wird dir vor dem Kauf angezeigt. Pro läuft monatlich und verlängert sich automatisch, bis du kündigst.</li>
<li>Die Zahlung läuft über Stripe. Wir erhalten keine Kartendaten.</li>
<li>Du kannst jederzeit im Konto kündigen. Pro bleibt dann bis zum Ende der bezahlten Zeit aktiv. Bereits bezahlte Zeiträume werden grundsätzlich nicht anteilig erstattet.</li>
<li>Aktionen, zum Beispiel gratis Probetage, gelten nur zu den angezeigten Bedingungen.</li>
<li>Ein gesetzliches Widerrufsrecht, soweit es für dich besteht, bleibt unberührt. Schreibe dazu an {_v("LEGAL_EMAIL")}.</li>
</ul>

<h2>7. Haftung</h2>
<p>Wir haften nur für Vorsatz und grobe Fahrlässigkeit, soweit das Gesetz es zulässt. Für Inhalte der KI-Antworten und für Folgen, die du daraus ziehst, übernehmen wir keine Haftung.
Zwingende gesetzliche Rechte, besonders von Verbraucherinnen und Verbrauchern, bleiben unberührt.</p>

<h2>8. Änderungen</h2>
<p>Wir können diese Bedingungen ändern. Wesentliche Änderungen kündigen wir in Lumora an. Wenn du danach weiter nutzt, gelten die neuen Bedingungen.</p>

<h2>9. Anwendbares Recht</h2>
<p>Es gilt Schweizer Recht. Gerichtsstand ist Basel, soweit das Gesetz nichts anderes zwingend vorsieht (zum Beispiel für Verbraucher mit Wohnsitz in der EU).</p>
""")
