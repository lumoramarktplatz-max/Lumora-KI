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
<li><b>Bilder erzeugen:</b> Die Beschreibung, die du eingibst, wird an Google (Gemini) gesendet, um das Bild zu erzeugen. Erzeugte Bilder werden nicht gespeichert; gespeichert wird nur, wie viele Bilder du heute erzeugt hast (für das Tageslimit).</li>
<li><b>Präsentationen:</b> Dein Thema wird an den KI-Anbieter gesendet (Google bzw. bei Pro Anthropic). Die Datei wird in deinem Browser gespeichert und nicht auf unserem Server.</li>
<li><b>Videos (nur Pro):</b> Für ein Video schreibt die KI ein Drehbuch aus deiner Beschreibung (diese wird wie eine Chatnachricht an Google bzw. Anthropic gesendet). Bild und Musik des Videos werden auf deinem Gerät erzeugt und aufgenommen. Das fertige Video wird nicht an uns hochgeladen und nicht gespeichert.</li>
<li><b>Dateien und Links:</b> Wenn du eine Datei anhängst, liest dein Browser sie, unser Server zieht den Text heraus und er wird mit deiner Nachricht an Google bzw. Anthropic gesendet. Die Datei selbst und ihr Text werden nicht gespeichert, im Verlauf bleibt nur der Dateiname. Ebenso rufen wir Webseiten ab, deren Adresse du in eine Nachricht schreibst.</li>
<li><b>Gedächtnis:</b> Texte, die du unter „Gedächtnis“ speicherst oder mit „Merk dir …“ angibst, werden bei uns gespeichert und bei jeder Antwort mitgeschickt. Du kannst sie jederzeit einzeln oder alle löschen.</li>
<li><b>Geteilte Chats:</b> Wenn du einen Chat teilst, kann jeder mit dem Link den Chat lesen, bis du das Teilen beendest oder den Chat löschst. Die Seite ist nicht für Suchmaschinen gedacht. Teile keine Chats mit privaten Angaben.</li>
<li><b>Bild bearbeiten:</b> Das Foto wird zusammen mit deiner Anweisung an Google gesendet und nicht gespeichert.</li>
<li><b>Geburtstag:</b> Dein Geburtsdatum (Tag, Monat, Jahr) wird bei uns gespeichert, damit Lumora altersgerecht antworten und dir zum Geburtstag ein Geschenk (Pro-Zeit) machen kann. Es wird nicht an Dritte weitergegeben.</li>
<li><b>Verbesserungsvorschläge:</b> Wenn du einen Vorschlag sendest, speichern wir den Text zusammen mit deinem Benutzernamen und dem Datum. Sehen können ihn nur du und der Betreiber, andere Nutzer nicht. Du kannst deine Vorschläge jederzeit selbst löschen; mit dem Konto werden sie ebenfalls gelöscht.</li>
<li><b>Websuche und Standort:</b> Damit Lumora aktuelle Fragen beantworten kann (zum Beispiel „Wo ist die nächste Apotheke?“), kann die KI das Internet durchsuchen. Dabei wird die Suchanfrage an Google (Suche über Gemini) bzw. bei Pro an Anthropic gesendet. Bei Fragen zu Orten in der Nähe fragt dich dein Browser, ob du deinen Standort teilen willst. Nur wenn du zustimmst, wird ein auf etwa 100 Meter gerundeter Standort zusammen mit dieser einen Nachricht an die KI übertragen. Er wird bei uns nicht gespeichert. Websuche und Standort kannst du in den Einstellungen ausschalten.</li>
<li><b>Sprache:</b> Wenn du das Mikrofon oder das Gespräch benutzt, wandelt dein Browser deine Stimme in Text um und liest Antworten laut vor. Je nach Browser (zum Beispiel Chrome) läuft die Spracherkennung über Server des Browser-Herstellers. Lumora selbst nimmt keine Tonaufnahmen auf und speichert keine. Gespeichert wird nur der erkannte Text, wie bei jeder Nachricht.</li>
<li><b>Alter:</b> Dein Geburtsjahr. Wir brauchen es, damit Lumora Kinder und Jugendliche altersgerecht behandelt und bestimmte Themen nicht beantwortet. Das Geburtsjahr ist für andere Nutzer nicht sichtbar.</li>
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
    return _page("Nutzungsbedingungen", """
<h1>Nutzungsbedingungen</h1>
<small>Stand: Dezember 2026</small>

<h2>1. Geltungsbereich und Anbieter</h2>
<p>Diese Bedingungen gelten für die Nutzung von Lumora (Webseite und Chat mit künstlicher Intelligenz). Wer Lumora anbietet, steht im <a href="/impressum">Impressum</a>.
Mit der Registrierung oder der Nutzung akzeptierst du diese Bedingungen. Abweichende Bedingungen von dir gelten nicht.</p>

<h2>2. Leistungen</h2>
<p>Lumora bietet einen Chat, in dem du Fragen stellst und Antworten einer künstlichen Intelligenz erhältst, auch zu Bildern, die du hochlädst.
Es gibt einen kostenlosen Plan mit einem Tageslimit und das kostenpflichtige Abo „Pro“ mit stärkerer KI und ohne dieses Limit.
Funktionen, verwendete KI-Modelle, Limits und Designs können sich ändern, ohne dass sich dadurch der Kern des Dienstes ändert.</p>

<h2>3. Verfügbarkeit und Wartung</h2>
<p>Wir bemühen uns, Lumora möglichst durchgehend anzubieten. Eine bestimmte Verfügbarkeit versprechen wir nicht. Wartungen, Störungen bei Dienstleistern
(zum Beispiel KI-Anbietern, Hosting oder Zahlungsabwicklung) und Überlastung können den Dienst zeitweise einschränken.
Im kostenlosen Plan kann die KI bei hoher Nachfrage kurz überlastet sein. Dann wiederholt Lumora die Anfrage selbst oder bittet dich, es später erneut zu versuchen.</p>

<h2>4. Hinweis zur KI</h2>
<p>Du chattest mit einer KI und nicht mit einem Menschen, ausgenommen die Nachrichten des Supports, die ein Mensch beantwortet.
Die Antworten werden automatisch erzeugt. Sie können falsch, unvollständig, veraltet oder missverständlich sein, auch wenn sie sicher klingen.
Prüfe wichtige Angaben selbst. Lumora gibt keine Rechts-, Medizin-, Steuer- oder Finanzberatung und ersetzt keine Fachperson.
Gib in den Chat keine sensiblen Daten ein (zum Beispiel Passwörter, Ausweis- oder Kartennummern).</p>

<h2>5. Konto, Alter und Jugendschutz</h2>
<ul>
<li>Du musst mindestens 11 Jahre alt sein. Bist du unter 16, brauchst du die Erlaubnis deiner Eltern oder Erziehungsberechtigten.</li>
<li>Bei der Registrierung gibst du dein Geburtsjahr an. Es muss stimmen. Falsche Angaben sind nicht erlaubt und können zur Sperre führen.</li>
<li>Abhängig vom Alter verändert Lumora seine Antworten. Für Kinder und Jugendliche sind sie einfacher gehalten, und Themen, die nicht für ihr Alter geeignet sind,
werden nicht beantwortet. Das ist eine Schutzmaßnahme und keine Garantie. Eltern bleiben für die Aufsicht verantwortlich.</li>
<li>Du bist für die Geheimhaltung deines Passworts verantwortlich. Teile es nicht. Wenn du einen Missbrauch vermutest, ändere das Passwort und melde dich beim Support.</li>
<li>Pro Person genügt ein Konto. Konten dürfen nicht verkauft oder übertragen werden.</li>
<li>Du kannst dein Konto jederzeit selbst löschen (Konto → Konto löschen).</li>
</ul>

<h2>6. Erlaubte und verbotene Nutzung</h2>
<p>Du darfst Lumora für legale, persönliche Zwecke nutzen. Nicht erlaubt sind insbesondere:</p>
<ul>
<li>rechtswidrige, hasserfüllte, bedrohende, diskriminierende oder pornografische Inhalte, und Inhalte, die Kinder gefährden;</li>
<li>Anleitungen zu Straftaten, Gewalt, Waffen, Betrug, Schadsoftware oder Selbstverletzung;</li>
<li>das Ausspähen oder Belästigen anderer Personen und das Ausgeben als eine andere Person;</li>
<li>das Umgehen von Limits, Altersregeln, Sperren oder Sicherheitsfunktionen;</li>
<li>automatisierte Massenabfragen, Angriffe, Tests auf Schwachstellen ohne unsere Erlaubnis und das Überlasten des Dienstes;</li>
<li>das Hochladen von Bildern oder Texten, an denen du keine Rechte hast oder die Rechte anderer verletzen.</li>
</ul>

<h2>7. Deine Inhalte und Rechte</h2>
<p>Die Inhalte, die du eingibst oder hochlädst, bleiben deine. Du räumst uns das Recht ein, sie zu verarbeiten, an die eingesetzten KI-Anbieter weiterzugeben und zu speichern,
soweit das nötig ist, um dir den Dienst zu bieten. Du bist dafür verantwortlich, dass du dazu berechtigt bist. Antworten der KI darfst du für eigene Zwecke verwenden.
Wir garantieren nicht, dass sie frei von Rechten Dritter sind oder dass ähnliche Antworten nicht auch anderen gegeben werden.</p>

<h2>8. Pro-Abo, Preis und Zahlung</h2>
<ul>
<li>Der aktuelle Preis wird dir vor dem Kauf angezeigt. Pro läuft monatlich und verlängert sich automatisch um einen Monat, bis du kündigst.</li>
<li>Die Zahlung läuft über Stripe. Wir erhalten und speichern keine Kartendaten.</li>
<li>Du kannst jederzeit im Konto kündigen. Pro bleibt dann bis zum Ende der bereits bezahlten Zeit aktiv. Danach wechselt dein Konto in den kostenlosen Plan.
Bereits bezahlte Zeiträume werden grundsätzlich nicht anteilig erstattet.</li>
<li>Preisänderungen gelten nur für neue Laufzeiten und nur, nachdem wir sie dir angezeigt haben. Du kannst vor der nächsten Verlängerung kündigen.</li>
<li>Gratis-Aktionen (zum Beispiel Probetage) gelten nur zu den angezeigten Bedingungen und meist nur einmal pro Person. Danach läuft das Abo zum normalen Preis weiter, wenn du nicht kündigst.</li>
<li>Schlägt eine Zahlung fehl, kann Pro enden. Dein Konto und deine Chats bleiben erhalten.</li>
<li>Ein gesetzliches Widerrufsrecht, soweit es für dich besteht, bleibt unberührt. Schreibe uns dazu über die E-Mail-Adresse im Impressum.</li>
</ul>

<h2>9. Sperre und Beendigung</h2>
<p>Wenn du gegen diese Bedingungen verstößt, können wir Inhalte entfernen, dein Konto zeitweise sperren oder dauerhaft löschen, bei schweren Verstößen auch ohne Vorwarnung.
Ein bezahltes Abo wird dann beendet. Ob und wie viel erstattet wird, entscheiden wir im Einzelfall und nach dem Gesetz. Wir können Lumora ganz oder teilweise einstellen.
Dann informieren wir dich nach Möglichkeit rechtzeitig vorher und beenden laufende Abos.</p>

<h2>10. Support</h2>
<p>Bei Fragen oder Problemen schreibst du dem Support über Lumora (Konto → Support) oder an die E-Mail-Adresse im Impressum. Wir antworten, sobald wir können, einen Anspruch auf eine bestimmte Antwortzeit gibt es nicht.</p>

<h2>11. Datenschutz</h2>
<p>Wie wir mit deinen Daten umgehen, steht in der <a href="/datenschutz">Datenschutzerklärung</a>.</p>

<h2>12. Haftung</h2>
<p>Wir haften für Vorsatz und grobe Fahrlässigkeit sowie in den Fällen, in denen das Gesetz eine Haftung zwingend vorsieht (zum Beispiel für Personenschäden).
Im Übrigen ist die Haftung ausgeschlossen, soweit das Gesetz es zulässt. Das gilt insbesondere für Inhalte und Folgen von KI-Antworten, für Schäden durch Ausfälle des Dienstes
oder von Dienstleistern und für Datenverlust, wenn du keine eigene Kopie wichtiger Inhalte angelegt hast. Zwingende Rechte von Verbraucherinnen und Verbrauchern bleiben unberührt.</p>

<h2>13. Änderungen der Bedingungen</h2>
<p>Wir können diese Bedingungen aus sachlichen Gründen ändern, zum Beispiel wegen neuer Funktionen, geänderter Gesetze oder Anforderungen von Dienstleistern.
Wesentliche Änderungen kündigen wir in Lumora an. Wenn du danach weiter nutzt, gelten die neuen Bedingungen. Wenn du nicht einverstanden bist, kannst du dein Konto löschen und, falls vorhanden, dein Abo kündigen.</p>

<h2>14. Schlussbestimmungen</h2>
<p>Es gilt Schweizer Recht unter Ausschluss des Kollisionsrechts. Gerichtsstand ist Basel, soweit das Gesetz nichts anderes zwingend vorsieht (zum Beispiel für Verbraucher mit Wohnsitz in der EU,
die sich auf die zwingenden Rechte ihres Wohnsitzstaates berufen können). Sollte eine Bestimmung unwirksam sein, bleibt der Rest wirksam. Anstelle der unwirksamen Bestimmung gilt eine wirksame, die dem Zweck am nächsten kommt.</p>
""")
