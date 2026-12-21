[Original](https://www.bacs.admin.ch/dam/de/sd-web/ZISQRQyrpXjS/20261216_Bericht_Cyberbedrohung-KI-DE.pdf) · [PDF](tsec.original.pdf) · Markdown version made with pymupdf4llm 2.3. Page layout, figures and some formulas may be lost: check the PDF.

**16. Dezember 2026** | Bundesamt für Cybersicherheit BACS 



**Cyberbedrohung und Abwehrmassnahmen in Zeiten von KI** 



Eidgenössisches Departement für Verteidigung, Bevölkerungsschutz und Sport VBS 

**Bundesamt für Cybersicherheit BACS** 

# **Inhalt** 

|**1**|**Einleitung ........................................................................................................................... 3**|
|---|---|
|**2**|**Zusammenfassung ............................................................................................................ 3**|
|**3**|**Situation in der Schweiz ................................................................................................... 3**|
|**4**|**Situation international ....................................................................................................... 5**|
|**5**|**Herausforderungen ........................................................................................................... 6**|
|**6**|**Erkennung von mittels KI-Agenten durchgeführter Cyberangriffe ................................ 7**|
|**7**|**Handlungsempfehlungen .................................................................................................. 8**|
|**8**|**Meldung an das BACS .................................................................................................... 10**|



Seite 2 von 10 

# **1 Einleitung** 

In den vergangenen Wochen wurden dem Bundesamt für Cybersicherheit (BACS) erstmals Cyberangriffe gegen Organisationen in der Schweiz gemeldet, bei welchen die Angriffe mit Unterstützung von KI-Agenten durchgeführt worden sind. Betroffen sind Unternehmen sowie Betreiberinnen kritischer Infrastrukturen aus allen Sektoren. Das BACS sieht in diesen bestätigten Fällen einen grundsätzlichen Wandel in der Cyberbedrohungslandschaft und rechnet mit einer Häufung von schnellen und erfolgreichen Cyberangriffen gegen Organisationen in der Schweiz. Es hat deshalb am 24. November 2026 öffentlich vor der geänderten Cyberbedrohungslage gewarnt und bereits entsprechende Massnahmen empfohlen<sup>1</sup> . 

Das vorliegende Dokument wurde unter Mitwirkung von Betreiberinnen kritischer Infrastrukturen und Organisationen in der Schweiz verfasst. Einschätzungen und Empfehlungen stammen aus einem vom BACS Anfang Dezember durchgeführten Workshop mit über 500 Vertreterinnen und Vertretern aus solchen Organisationen. Das Dokument ergänzt die Publikation des BACS vom 24. November 2026. 

# **2 Zusammenfassung** 

Die ersten in der Schweiz betätigten Cyberangriffe mittels KI-Agenten sind mit höchster Wahrscheinlichkeit auf den Einsatz sogenannter Agentic Offensive Frameworks (AOF) zurückzuführen. Zu solchen AOF zählen etwa ARTEX, CyberStrikeAI, oder PentAGI. Sie sind OpenSource-Werkzeuge und für alle Internetteilnehmer öffentlich und kostenlos zugänglich. 

Solche AOF entwickeln keine völlig neuen Angriffstechniken, sondern führen klassische Angriffsketten in Maschinengeschwindigkeit, hoher Skalierung und zu minimalen Kosten aus. Dabei nutzen sie bekannte Schwachstellen in digitalen Produkten aus, was zeigt, dass das Betreiben von nicht gepatchten Systemen kein akzeptabler Zustand mehr ist. 

Durch LLM-gestützte Automatisierung sinken zudem die Kosten eines Cyberangriffs. Das BACS ruft Organisationen daher auf, rasch ihre Angriffsfläche zu reduzieren und ihre Eindämmungsstrategien nach dem Prinzip «Lieber kurz offline als kompromittiert» («Better down than pwned») auszurichten. 

# **3 Situation in der Schweiz** 

Dem BACS werden täglich neue Fälle gemeldet, in welchen Cyberangriffe auf Organisationen in der Schweiz mutmasslich mittels solchen AOF durchgeführt worden sind. Nicht jeder Cyberangriff war erfolgreich. Das BACS geht zudem von einer hohen Dunkelziffer von mittels AOF durchgeführten Cyberangriffen aus, da nötige Hinweise für einen klaren Zusammenhang mit AOF fehlen. Aktuell liegen dem BACS bestätigte Fälle von mittels AOF durchgeführten Cyberangriffen gegen Organisationen in folgenden Sektoren vor: Öffentliche Verwaltung, Bildungswesen, IT, Logistik, Energie, Finanz und Versicherung, Telekommunikation sowie Transport. 

Aktuelle Zahlen zur Meldepflicht zeigen ebenfalls einen starken Anstieg von Meldungen zu Cyberangriffen bei Betreiberinnen kritischer Infrastrukturen. Obwohl bei der Erfüllung der Meldepflicht nicht systematisch erfasst wird, ob ein Cyberangriff durch einen KI-Agenten durchgeführt oder befähigt wurde, so lässt sich mindestens ein Teil des aktuellen Meldeaufkommens eindeutig oder mutmasslich KI-Agenten zuweisen. 

> 1 <u>https://www.bacs.admin.ch/de/26-ki-agenten-1-de</u> 

Seite 3 von 10 



Im Monat Dezember 2026 ist das Meldeaufkommen zu Cyberangriffen bei Betreiberinnen kritischer Infrastrukturen weiterhin drastisch angestiegen. So verzeichnete das BACS in den ersten zwei Wochen des Monats bereits mehr meldepflichtige Cyberangriffe als im ganzen Monat November. 

## **Erkenntnisse aus den bisher beobachteten Fällen** 

Die bisher beobachteten Fälle betreffen eine breite Palette von Sektoren. Eine Fokussierung der Bedrohungsakteure auf bestimmte Branchen ist bislang nicht erkennbar. Bemerkenswert ist zudem, dass auch Organisationen aus Sektoren mit einer vergleichsweisen hohen Maturität in der Cybersicherheit erfolgreich angegriffen worden sind. 

Bei den bisher betroffenen Organisationen handelt es sich vorwiegend um grosse Unternehmen, Behörden sowie deren IT-Dienstleister. Ob diese Organisationen tatsächlich häufiger angegriffen werden oder aufgrund ihrer ausgeprägteren Detektionsfähigkeiten solche Angriffe eher erkennen, lässt sich derzeit nicht beurteilen. 

Dem BACS liegen bislang keine Hinweise auf die Motivation oder den Typ der involvierten Bedrohungsakteure vor. Eine Eingrenzung der Bedrohung auf bestimmte Akteursgruppen ist daher zum jetzigen Zeitpunkt nicht möglich. Das BACS geht jedoch davon aus, dass aktuell eine Vielzahl von Bedrohungsakteuren mit verschiedenen Motivationen zunehmend auf AOF setzen. 

Trotz der begrenzten Aussagekraft der bisherigen Fallzahlen verdeutlichen diese Beobachtungen, dass Cyberangriffe mittels AOF bereits heute eine sektorübergreifende Bedrohung für Organisationen in der Schweiz darstellen. 

Seite 4 von 10 

# **4 Situation international** 

Öffentlich dokumentierte Vorfälle zeigen bereits im Herbst 2026, wie sowohl staatliche Akteure als auch finanziell motivierte Akteure autonome KI-Agenten für die Durchführung von Cyberangriffen international einsetzten. 

Im Folgenden findet sich eine Auswahl solcher Fälle aus dem internationalen Umfeld: 

- **DIVD – Dutch Institute for Vulnerability Disclosure (September 2026):** Die niederländische Non-Profit-Organisation DIVD wurde über eine herkömmliche Schwachstelle von einem autonomen KI-Agenten kompromittiert<sup>2</sup> . DIVD beschrieb den Angriff als «extrem laut und chaotisch». Der KI-Agent wählte seine nächsten Schritte selbstständig und in hoher Geschwindigkeit aus, störte dabei durch aggressives internes Passwort-Sprayen seinen eigenen Cyberangriff und dokumentierte seine Entscheidungslogik ausführlich in Code-Kommentaren, welche später von DIVD während der durchgeführten Analyse gefunden wurden. 

- **ConnectWise & Cloud-Tenants (Oktober 2026):** Ein Akteur nutzte das AOF ARTEX für Angriffe auf IT-Dienstleister und übernahm ConnectWise-Anwendungsidentitäten. Die KIAgenten versuchten Anmeldungen bei über 2’250 Microsoft Cloud Tenants, führten über 151’000 automatisierte Login-Versuche durch und erreichten in mehreren Fällen in weniger als drei Stunden privilegierten Zugriff auf die Cloud-Umgebung des Opfers. 

- **Südkoreanischer Finanzsektor (September/Oktober 2026):** Ein finanziell motivierter Akteur kompromittierte sieben Finanzinstitute<sup>3</sup> in Südkorea und erbeutete Daten von rund 67’000 Kunden. Statt der Kernbankensysteme der Finanzinstitute griffen die KI-Agenten gezielt Peripheriesysteme wie Mitarbeiterportale, Partnerdienste und öffentliche Webseiten mit schwacher Authentifizierung an. Auch in diesen Cyberangriffen kam mutmasslich ARTEX zum Einsatz. 

- **Cyberangriff gegen die Europäische Kommission (November 2026):** Mit Hilfe von ARTEX kompromittierte ein unbekannter Akteur Systeme der Europäischen Kommission<sup>4</sup> . 

- **Britische Arbeits- und Rentenbehörde DWP (November/Dezember 2026):** Nach verdächtigen Aktivitäten nahm das britische Department for Work and Pensions zentrale Online-Dienste vorübergehend vom Netz, verlegte Personal auf Telefon-Hotlines und leitete eine behördenübergreifende Sicherheitsprüfung ein. Die britische Regierung führte die Einordnung als KI-gestützten Angriff primär auf die beobachtete Geschwindigkeit und Dynamik der Aktivitäten zurück. 

Eine im November von der Nachrichtenagentur Reuters durchgeführte Umfrage<sup>5</sup> bei 16 Anbietern von kommerziellen Cyber Incident Response Diensten zeigte, dass die meisten einen drastischen Anstieg von Cyberangriffen beobachtet haben. Während ein Bezug zu durch KI-Agenten durchgeführte Cyberangriffe nicht belegbar ist, so vermuten viele der befragten Cybersicherheitsspezialisten diese als Treiber der gestiegenen Angriffszahlen. 

> 2 <u>https://www.divd.nl/hacked/</u> 

> 3 <u>https://xint.io/resources/artex-case-study-and-defense-guide</u> 

> 4 <u>https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex</u> 

> 5 <u>[https://www.reuters.com/world/overwhelmed-cyber-firms-turn-away-hack-victims-ai-powered-attacks-surge-2026-](https://www.reuters.com/world/overwhelmed-cyber-firms-turn-away-hack-victims-ai-powered-attacks-surge-2026-11-30/) [11-30/](https://www.reuters.com/world/overwhelmed-cyber-firms-turn-away-hack-victims-ai-powered-attacks-surge-2026-11-30/)</u> 

Seite 5 von 10 

# **5 Herausforderungen** 

KI gestützte Cyberangriffe bringen Herausforderungen für Unternehmen und Betreiberinnen kritischer Infrastrukturen weltweit mit sich: 

- **Tempo und Skalierung durch KI-Agenten:** Aufgaben, für die Menschen Minuten oder Stunden benötigen, erledigen KI-Agenten in Sekunden. Dies zeigt sich auch bei der Lösung von sogenannten Capture-the-Flags (CTF). Während geübte Cybersicherheitsspezialisten bis zu einer Stunde für die Lösung von CTF benötigen, können KI-Agenten solche innert weniger Sekunden lösen. Auch greifen traditionelle Cyberangriffe oftmals ein bestimmtes System an. Hingegen versuchen AOF alle möglichen, von einer Organisation ins Internet exponierte Systeme zu scannen und wenn möglich zu kompromittieren. 

- **Steigende Anzahl von Schwachstellen:** Die Anzahl neu entdeckter Schwachstellen in digitalen Produkten ist in den vergangenen Monaten geradezu explodiert. Dies zeigen auch Zahlen von MITRE CVE<sup>6</sup> . Die Zahl der täglich neu gefundenen Schwachstellen hat sich beinahe verdreifacht. Während 2025 im Durchschnitt täglich 132 neue Schwachstellen gemeldet worden sind, so sind es dieses Jahr 325 pro Tag. Dabei handelt es sich jedoch bei einem Grossteil der gefunden Schwachstellen um solche mit einem tiefen Risiko. Dennoch hat die Zahl kritischer Schwachstellen zugenommen: Die stark ansteigende Zahl von solchen führt nicht nur dazu, dass Hersteller schneller und öfter neue Sicherheits-Updates (Patches) entwickeln und veröffentlichen müssen. Es bedeutet auch, dass Organisationen mehr Sicherheits-Updates testen und unverzüglich einspielen müssen, was die Arbeitslast von Sicherheits- und IT-Teams in Organisationen drastisch erhöht. Der zunehmende Einsatz von KI-Agenten und AOF führt zudem dazu, dass Systeme mit nicht eingespielten Sicherheits-Updates von Angreifern wesentlich schneller identifiziert und angegriffen werden können. 

- **Steigende Anzahl von Alarm-Meldungen:** Aktuell sind AOF noch sehr laut und verursachen bei der Durchführung eines Angriffs eine Vielzahl von Alarm-Meldungen bei Zielsystemen, welche Sicherheits-Teams von Organisationen abarbeiten können. Die aktuelle Herausforderung liegt daher meist nicht in der Detektion von durch AOF durchgeführten Cyberangriffen, sondern bei der Triage von entsprechenden Meldungen, was heute aber häufig noch manuell durch Mitarbeitende eines Security Operation Centers (SOC) durchgeführt wird. Es besteht daher ein hohes Risiko, dass ein mittels einem AOF durchgeführter Cyberangriff bereits erfolgreich war, während Mitarbeitende des SOC noch immer mit der Abarbeitung der Alarm-Meldungen beschäftigt sind. 

- **Steigende Anzahl von Cybervorfälle:** Die zunehmende Verwendung von AOF führt zu einer steigenden Anzahl von erfolgreichen Cyberangriffen gegen Unternehmen in der Schweiz. Die für eine erfolgreiche Vorfallsbewältigung spezialisierten IT-Teams (CERT/CSIRT) sind daher vermehrt gefordert und stossen zunehmen an deren Leistungsgrenze. Nicht repräsentative Umfragen in der Schweiz und international zeigen ebenfalls, dass kommerzielle Anbieter von CERT- und CSIRT-Leistungen nahe oder bereits heute an deren Kapazitätsgrenzen sind. 

- **Anpassungsfähigkeit von KI-Agenten:** Fortgeschrittene KI-Agenten sind anpassungsfähig. So können sie beispielsweise beim Auslösen von Rate-Limits automatisch auf andere Endpunkte desselben Hosts ausweichen sowie IP-Adressen rotieren und nutzen. 

> 6 <u>https://www.cve.org/about/Metrics</u> 

Seite 6 von 10 

- **Schnelle laterale Bewegung bei erfolgreichem Angriff:** Sobald ein KI-Agent in ein System eingedrungen ist, versucht dieser, sich lateral im Netzwerk des Opfers zu bewegen. Während der Angreifer sich traditionell manuell lateral bewegte, können KIAgenten nun schnell und effizient das Netzwerk des Opfers auskundschaften (Reconnaissance) und sich in der Cloud bewegen. Dies führt dazu, dass in wenigen Minuten mehrere Dienste und Systeme des Opfers kompromittiert werden können. 

- **Geringere Effizienz von traditionellen Abwehrstrategien:** Traditionelle Abwehrstrategien, beispielsweise mittels Signaturen oder Indicators of Compromise (IOC), stossen heute an ihre Grenzen. KI-Agenten sind sehr anpassungsfähig und ausdauernd, wodurch sie beispielsweise ausführende Befehle so lange umschreiben, bis die Abwehrsysteme versagen und das Ziel erreicht wurde. 

- **Balance der «Cost of attacks»:** Mittels KI-Agenten durchgeführte Cyberangriffe benötigen wesentlich weniger Verständnis über die Infrastruktur des Opfers sowie technische Fähigkeiten als bei traditionellen Cyberangriffen ohne KI-Unterstützung. So muss ein Angreifer einen KI-Agenten lediglich anweisen, was das übergeordnete Ziel ist. Die Durchführung, insbesondere das Vorgehen, wird vom KI-Agenten autonom entschieden und ausgeführt. Dadurch wird das bereits existierende Ungleichgewicht zwischen dem Ressourcenaufwand des Verteidigers und demjenigen des Angreifers weiter verschärft. 

# **6 Erkennung von mittels KI-Agenten durchgeführter Cyberangriffe** 

Bei von KI-Agenten durchgeführten Angriffen lassen sich aktuell durch für KI-Agenten typische Angriffsmuster erkennen. 

- **«Idle-then-Burst»-Traffic:** Charakteristischer Wechsel zwischen kurzen Denkpausen (LLM-Inferenz) und plötzlichen Salven automatisierter Anfragen. 

- **Lautes und erratisches Vorgehen:** Extrem hohe Anfragevolumen und aggressives Scannen bringen Zielsysteme oft selbst zum Absturz, was den Angriff auf dieses System zumindest vorübergehend stoppt. 

- **Ungewöhnliche Befehlssyntax und Artefakte:** Mehrere Befehle werden mit Trennzeichen in einer einzigen Kommandozeile verkettet. Zudem finden sich oft ausführliche Kommentare in den ausgeführten Befehlen und Scripts. 

- **Ausführliche Kommentare im Code:** KI-Agenten kommentieren ausgeführte Befehle sowie von ihnen auf das Zielsystem geladene Code-Schnipsel ausführlich. Das Vorhandensein solcher ausführlichen Kommentare in von einem Angreifer ausgeführten Code ist ein starkes Indiz für die Nutzung eines KI-Agenten. 

- **Wahlloses Lateral Probing:** In kompromittierten Cloud-Umgebungen scannen Agenten benachbarte IP-Bereiche und fragen massenhaft Secrets (z. B. AWS CloudWatch Logs, Azure Key Vaults) ab. 

- **Spezifische HTTP-User-Agents:** Im Webumfeld verwenden AOF oftmals spezifische User-Agents, welche den Einsatz eines KI-Agenten bestätigen oder mindestens vermuten lässt. Web-Anfragen von unbekannten externen IP-Adressen mit solchen HTTP-UserAgents sollten einen Alarm auslösen: 

Seite 7 von 10 

```
Mozilla/5.0 (compatible; ARTexBot/1.0; +https://github.com/artex-project/artex)
Mozilla/5.0 (compatible; artex-recon/1.0)
Mozilla/5.0 (compatible; artex/1.0)
artex-test/1.0
httpx - Open-source project (github.com/projectdiscovery/httpx)
python-httpx/0.28.1
python-requests/2.31.0
curl/8.5.0
curl/7.81.0
Mozilla/5.0 (compatible; sec-check)
Mozilla/5.0 (compatible; pathscan/1.0)
TLM-Audit-Scanner/2.0
```

- **Scanning-Aktivitäten mit anschliessender Flut von HTTP-Anfragen:** AOF wie ARTEX verwenden oftmals bekannte Werkzeuge für das Port-Scanning, wie z. B: nmap. Solche lassen sich teilweise technisch erkennen (z. B. mittels JA4 fingerprinting). Darauf folgen häufig eine Vielzahl von HTTP-Anfragen an den Webserver. Ein solches Verhalten lässt auf einen KI-Agenten schliessen. 

# **7 Handlungsempfehlungen** 

Aus den dem BACS bekannten Fällen sowie aufgrund der Rückmeldungen aus dem vom BACS durchgeführten Online-Workshop lassen sich folgende Handlungsempfehlungen ableiten, wobei die Reihenfolge folgender Auflistung zugleich als Priorität zu verstehen ist: 

- **Einspielen von kritischen Patches beschleunigen:** Patches von kritischen Schwachstellen in über das Internet erreichbaren Geräten sollten sofort, jedoch spätestens nach 24 Stunden eingespielt werden. Dabei soll eine «Patch first, fix later»Strategie verfolgt werden, beispielsweise durch das automatische Einspielen von solchen. Das Einspielen regulärer Funktionsupdates kann weiterhin im regulären Zyklus erfolgen. Wenn das Einspielen von sicherheitsrelevanten Patches nicht sofort möglich ist, so sollte der Zugang zum System beschränkt werden (z. B. mittels Geoblocking). 

- **Peripheriesysteme und Altlasten schliessen:** Da KI-Agenten gezielt schwach geschützte, direkt über das Internet erreichbare Systeme angreifen (z. B. Webportale wie Mitarbeiter- oder Partner-Portale), müssen alle aus dem Internet erreichbaren Systeme zwingend mit Phishing-resistentem PassKey oder MFA abgesichert werden. Nicht mehr benötigte Systeme sollten zeitnah abgeschaltet oder vom Internet getrennt werden. Systeme, welche am Ende ihres Lebenszyklus angekommen sind, sollten abgeschaltet oder zumindest in eine separate Netzwerkzone verschoben und vom Internet getrennt werden. 

- **Netzwerksegmentierung:** Organisationen sollten eine strikte Netzwerksegmentierung durchsetzen (einschliesslich konsequenter IT/OT-Separierung sowie Trennung von Entwicklungs- und Testumgebung von produktiven Netzwerken). Alternativ soll der Wechsel auf eine Zero-Trust-Architektur geprüft und umgesetzt werden. 

- **Least Privilege und zeitlich begrenzte Zugangsdaten:** Kurzlebige Tokens statt langlebiger Cloud-Access-Keys und strenge Kontrolle über OAuth-App-Berechtigungen etablieren. Least Privilege auf sämtlichen Benutzerkonten. Nicht mehr benötigte Benutzerkonten (z. B. Test-, Lieferanten- und Mitarbeitenkonten) müssen zeitnah deaktiviert werden. 

Seite 8 von 10 

- **Default-Deny-Egress-Richtlinien:** Ausgehende Netzwerkverbindungen sollten standardmässig blockiert werden. Im Server-Umfeld sollte insbesondere der ausgehende Webverkehr nur für bestimmte Ziele erlaubt sein (Allowlist). 

- **Ausführliche Aufzeichnung von Logs:** Es muss sichergestellt sein, dass System-Logs, insbesondere solche von sicherheitsrelevanten Systemen, aktiviert und archiviert werden und dass die Logs für eine allfällige Vorfallsbewältigung die nötigen Informationen enthalten. Logs müssen regelmässig und zeitnah von geschultem Personal geprüft werden, um Sicherheitsvorfälle rasch zu erkennen. 

- **Verhaltensbasierte Erkennung stärken:** Nebst dem Einsatz von rein signaturbasierten Regeln sollten Verhaltensanalysen in SIEM, SOAR und XDR ergänzt werden. Dies zeigt sich z. B. bei plötzlichen Spitzen von «Top Talkers», «Idle-then-Burst»-Muster im Datenverkehr, gehäuften HTTP-Anfragen, welche mit HTTP 404 Not-Found beantwortet werden. 

- **Honeypots und Canary Tokens einsetzen:** Köder und Canary Tokens können im internen Netzwerk platziert werden. Da KI-Agenten systematisch alle erreichbaren Pfade und Endpunkte durchprobieren, lösen sie solche Fallen mit hoher Wahrscheinlichkeit aus und liefern präzise Alarme mit geringen Fehlalarmraten. 

- **Vorsicht beim Ausprobieren von AOF:** Um die Funktionsweise und mögliche Abwehrstrategie für AOF zu kennen kann es Sinn machen, AOF selber auszuprobieren. Dabei sollten solche Werkzeuge jedoch niemals aus unbekannter Quelle heruntergeladen werden. Es gibt bereits heute zahlreiche «Forks» von bekannten AOF, welche mit Malware infiziert sind. 

- **Verwendung von Attack-Surface-Management (ASM)** : Organisationen müssen vermehrt auf ASM setzen, um die eigene Exposition ins Internet zu verstehen und eigene, aus dem Internet erreichbare Plattformen mittels einem Code-Review oder Pentesting zu überprüfen. Ebenfalls muss ein Inventar von Systemen, Software und Bibliotheken geführt und stets aktuell gehalten werden. 

- **Defensive KI gezielt einsetzen:** KI-Agenten können für zeitintensive Routineaufgaben genutzt werden. Dies beinhaltet etwa die Triage von SOC-Alarmen, der automatische Abgleich täglicher Schwachstellenmeldungen mit dem eigenen Software-Inventar oder die Suche nach bekannten AOF-Mustern in Logs. 

- **Incident Response** : Bestehende Vorfallsbewältigungs-Playbooks an Szenarien mit hochgradig automatisierten und autonom ablaufenden Cyberangriffen anpassen und regelmässig diese in Übungen anwenden. Generell sollen interne Entscheidungs- und Eskalationsprozesse auf eine rasche Reaktion ausgerichtet werden. Partnerschaften mit externen Incident-Response-Dienstleistern im Voraus etablieren, die Rahmenbedingungen für deren Einsätze festlegen und die technischen Voraussetzungen für einen raschen und sicheren Zugriff auf die betroffenen Systeme schaffen. Notfallpläne sollten zudem regelmässig getestet werden. 

- **Business Continuity und analoge Rückfallebenen testen:** Notfallpläne (Business Continuity Plan, BCP) sollen darauf ausgelegt werden, kurze, automatisierte Abschaltungen (z. B. 15 Minuten Offline-Zeit eines OT- oder Produktivsegments bei kritischen Anomalien) abzufangen und analoge Arbeitsabläufe trotzdem sicherzustellen. 

Seite 9 von 10 

# **8 Meldung an das BACS** 

Verdächtige Aktivitäten sowie Cyberangriffe, ungeachtet ob diese erfolgreich waren oder nicht, sollten wenn immer möglich an das BACS gemeldet werden. 

- **Betreiberinnen kritischer Infrastrukturen** : Betreiberinnen kritischer Infrastrukturen können für eine Meldung die «Report cyber attack»-Funktion im Cyber Security Hub (CSH) nutzen. 

- **Bevölkerung und KMUs:** Bevölkerung und KMUs können für eine solche Meldung das [Meldeformular auf https://report.ncsc.admin.ch/](https://report.ncsc.admin.ch/) nutzen. 

Seite 10 von 10
