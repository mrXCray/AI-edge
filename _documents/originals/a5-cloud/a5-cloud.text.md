[Original](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5_Betriebsmodul-Cloud-Infrastruktur.pdf?__blob=publicationFile&v=6) · [PDF](a5-cloud.original.pdf) · Markdown version made with pymupdf4llm 2.3, headings restored from the PDF outline, hyphenation repaired by a script. Cover, table of contents and running headers are omitted.

# A5 – Betriebsmodul Cloud-Infrastruktur

<!-- p. 2 -->

## Änderungshistorie

|**_Version_**|**_Datum_**|**_Name_**|**_Beschreibung_**|
|---|---|---|---|
|1.0|11.12.2026|T 24|Erstveröffentlichung|

_Tabelle 1: Änderungshistorie_

Bundesamt für Sicherheit in der Informationstechnik Postfach 20 03 63 53133 Bonn E-Mail: aisecurity@bsi.bund.de Internet: https://www.bsi.bund.de © Bundesamt für Sicherheit in der Informationstechnik 2026

<!-- p. 4 -->

## 1 Einleitung

### 1.1 Über A5

Die Vertrauenswürdigkeit von KI-Systemen ist zu einer zentralen Voraussetzung für deren verantwortungsvollen Einsatz geworden, sowohl aus technischer und organisatorischer als auch aus regulatorischer Sicht. Für Entscheiderinnen und Entscheider geht es dabei um die Verlässlichkeit, Sicherheit und Rechtskonformität von KI-Anwendungen, für Entwicklerinnen und Entwickler um die Grundlage robuster, nachvollziehbarer und beherrschbarer Systeme. Unzureichend abgesicherte KI kann nicht nur zu fehlerhaften oder verzerrten Ergebnissen führen, sondern auch erhebliche Risiken für Sicherheit, Grundrechte und gesellschaftliche Akzeptanz bergen. Mit der KI-Verordnung der Europäischen Union, dem Cyber Resilience Act sowie weiteren regulatorischen Rahmenwerken sind die Anforderungen an vertrauenswürdige KI nicht länger ausschließlich Best Practice, sondern werden zunehmend zu einer messbaren und nachweispflichtigen Voraussetzung für die Zulässigkeit und Marktfähigkeit vieler KI-Systeme.

Die Prüfarchitektur „AI Audit and Assurance Assessment Architecture“ (A5) richtet sich an alle Akteure entlang der KI-Wertschöpfungskette, von Anbietern über Betreiber bis hin zu den mit Entwicklung, Betrieb und Aufsicht betrauten Einheiten. Ziel ist es, eine strukturierte Orientierung für die Entwicklung, Bereitstellung und den Betrieb fairer, sicherer und regelkonformer KI-Systeme zu bieten und damit einen belastbaren Beitrag zur Vertrauenswürdigkeit von KI über deren gesamten Lebenszyklus zu leisten.

### 1.2 Charakter und Aufbau

Das vorliegende A5 Betriebsmodul Cloud-Infrastruktur ist ein vertikal ausgerichtetes Modul und ergänzt das Horizontale Trustworthiness Basismodul um diejenigen Anforderungen, die spezifisch aus der Betriebsart eines cloudbasierten KI-Systems erwachsen. Es adressiert die besonderen Voraussetzungen, die sich ergeben, wenn die zugrundeliegende Infrastruktur sowie wesentliche System- und Plattformkomponenten über Cloud-Dienste bereitgestellt werden.

Das Modul umfasst Anforderungen, die den Nachweis der Sicherheit der zugrundeliegenden Cloud-Dienste zum Gegenstand haben und unmittelbar an die im Basismodul verankerten Mutterprozesse, insbesondere Risiko- und Sicherheitsmanagement sowie die Anforderungen an Auditierbarkeit und Nachweisführung, anknüpfen. Sie benennen den Verantwortungsträger sowie etwaige Abhängigkeiten und enthalten ergänzende, nach Anbieter- und Betreiberrolle differenzierte Hinweise, die als strukturierte Orientierung zur Umsetzung zu verstehen sind, ohne mögliche Maßnahmen abschließend vorzuschreiben.

<!-- p. 5 -->

## 2 Governance, Compliance und Scope (GCS)

Im Folgenden werden Maßnahmen aufgeführt, die einen geregelten Rahmen für die Governance von KI in der Einrichtung schaffen sollen, indem sie Geschäftsziele und Nutzungskontext klären, Verantwortlichkeiten, Rollen und Richtlinien festlegen sowie übergreifende Vorgaben zu Risiko, Qualität, Sicherheit und menschlicher Aufsicht über den gesamten KI-Lebenszyklus verankern.

### GCS.2 Governance, Rollen und Policies festlegen

#### GCS.2.5 Nachweis der Sicherheit der zugrundeliegenden Cloud-Dienste dokumentieren

**Kriterium:** Verantwortungsträger soll den Nachweis der Sicherheit der zugrundeliegenden Cloud-Dienste durch Bereitstellung eines C5-Prüfberichts (sowohl bei eigenen als auch bei fremdbezogenen Cloud-Diensten), dessen Geltungsbereich die für das KI-System relevanten Cloud-Dienste sowie sämtliche anwendbaren C5-Anforderungen vollständig umfasst, dessen Berichtszeitraum bei einer Berichterstattung vom Typ 2 den vollständigen A5-Prüfungszeitraum abdeckt (bei zeitlichen Lücken ergänzt um Nachweise und eine nachvollziehbare Darlegung, wie diese Lücken geschlossen wurden) bzw. bei einer Berichterstattung vom Typ 1 zum A5-Prüfungsstichtag hinreichend aktuell ist, der bei einer A5-Berichterstattung vom Typ 2 ebenfalls dem Typ 2 entspricht, der durch qualifiziertes und unabhängiges Personal erstellt wurde, die durchgeführten Prüfungshandlungen nachvollziehbar beschreibt und vor dem A5-Prüfungsstichtag (Berichterstattung vom Typ 1) bzw. vor dem Ende des A5-Prüfungszeitraums (Berichterstattung vom Typ 2) vorliegt, einschließlich einer Bewertung der darin enthaltenen Feststellungen (Exception Notes begründen nicht automatisch eine Abweichung im Sinne der A5-Prüfmethodik; Einschränkungen des C5-Prüfungsurteils, die sich auf für das Bewertungsobjekt relevante Cloud-Dienste beziehen, gelten als wesentliche Abweichung im Sinne des Abschnitts 3.4.10 der A5-Prüfmethodik) sowie eines Änderungsmanagements zur Bewertung der Auswirkungen von Änderungen an den Cloud-Diensten und zur zeitnahen Nachverfolgung festgestellter Probleme durch angemessene Minderungsmaßnahmen dokumentieren.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter**: Ziel ist es, die Sicherheit der dem KI-System zugrundeliegenden Cloud-Dienste durch einen geeigneten C5-Prüfbericht und eine lückenfreie Nachweisabdeckung zu belegen. Dazu können die relevanten Dienste, Komponenten und Betriebsumgebungen dem Geltungsbereich des C5-Prüfberichts gegenübergestellt werden, unabhängig davon, ob die Cloud-Dienste selbst oder durch Dritte betrieben werden. Berichtstyp und Berichtszeitraum können mit Typ und Prüfungszeitraum der A5-Prüfung abgeglichen werden. Zeitliche Lücken können in einer Übersicht dargestellt und ihre Schließung beispielsweise durch Eigenerklärungen des Cloud-Anbieters, zusätzliche Prüfnachweise oder dokumentierte Ergebnisse einer laufenden Überwachung nachvollziehbar erläutert werden. Die Eignung dieser Nachweise kann anhand der Dauer der Lücke, relevanter Änderungen und aufgetretener Vorfälle beurteilt werden. Exception Notes im C5-Prüfbericht können hinsichtlich ihrer Auswirkungen auf das KI-System unter Berücksichtigung kompensierender Kontrollen und bereits erfolgter Abhilfemaßnahmen bewertet werden; sie sind dabei von Einschränkungen des C5-Prüfungsurteils zu unterscheiden. Ergänzend können Änderungen an den Cloud-Diensten sowie festgestellte Probleme mit ihren Auswirkungen, Minderungsmaßnahmen und Bearbeitungsständen im bestehenden Änderungsmanagement erfasst werden.

**Betreiber**: siehe Anbieterhinweis

<!-- p. 6 -->

#### GCS.2.6 Nachweis der tatsächlichen Erfüllung von korrespondierenden Kontrollen aus C5-Prüfberichten dokumentieren

**Kriterium:** Verantwortungsträger soll den Nachweis der tatsächlichen Erfüllung sämtlicher anwendbarer korrespondierender Kontrollen aus C5-Prüfberichten, die ihn als Nutzenden betreffen (auch bei gleichzeitiger Betreiber- und Nutzerrolle für einen eigenen Cloud-Dienst), einschließlich der Erfassung nicht nachweislich abgedeckter Kontrollen als Abweichung bei der Kriterienerfüllung und der Schließung solcher Nachweislücken durch einen vor dem A5-Prüfungsstichtag (Berichterstattung vom Typ 1) bzw. Ende des A5-Prüfungszeitraums (Berichterstattung vom Typ 2), außerhalb der A5-Prüfung erstellten separaten Prüfnachweis über die offenen Kontrollen dokumentieren.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter**: Ziel ist es, die tatsächliche Erfüllung der korrespondierenden Kontrollen bei Nutzenden aus C5-Prüfberichten nachzuweisen, die den Verantwortungsträger als Nutzenden betreffen, und offene Nachweislücken zu schließen. Dazu können die ausgewiesenen CUECs auf ihre Anwendbarkeit geprüft und in einer Kontrollmatrix den zuständigen Stellen, umgesetzten Maßnahmen und zugehörigen Nachweisen zugeordnet werden. Dies umfasst auch die Nutzerrolle bei einem selbst betriebenen Cloud-Dienst. Für als nicht anwendbar eingestufte Kontrollen können die jeweiligen Gründe festgehalten werden. Nicht nachweislich abgedeckte Kontrollen können mit ihrem Umsetzungs- und Nachweisstatus erfasst werden. Zur Schließung der Nachweislücken kann ein auf die offenen Kontrollen begrenzter separater Prüfbericht herangezogen werden, beispielsweise ein ergänzender C5-Prüfbericht oder ein geeigneter Prüfbericht nach ISAE 3000. Dieser wird außerhalb der A5-Prüfung erstellt und als Nachweis für die Kriterienerfüllung bereitgestellt; er ersetzt nicht die tatsächliche Umsetzung der betreffenden Kontrollen.

**Betreiber**: siehe Anbieterhinweis
