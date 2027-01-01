[Original](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5-Pruefmethodik.pdf?__blob=publicationFile&v=5) · [PDF](a5-method.original.pdf) · Markdown version made with pymupdf4llm 2.3, headings restored from the PDF outline, hyphenation repaired by a script. Cover, table of contents and running headers are omitted.

# A5-Prüfmethodik nach ISAE 3000

<!-- p. 2 -->

## Änderungshistorie

|**_Version_**|**_Datum_**|**_Name_**|**_Beschreibung_**|
|---|---|---|---|
|1.0|11.12.2026|T 24|Erstveröffentlichung|

_Tabelle 1: Änderungshistorie_

Bundesamt für Sicherheit in der Informationstechnik Postfach 20 03 63 53133 Bonn E-Mail: aisecurity@bsi.bund.de Internet: https://www.bsi.bund.de © Bundesamt für Sicherheit in der Informationstechnik 2026

<!-- p. 4 -->

## 1 Einleitung

### 1.1 Vorbemerkungen

Das BSI gestaltet als die Cybersicherheitsbehörde des Bundes die Informationssicherheit in der Digitalisierung durch Prävention, Detektion und Reaktion für Staat, Wirtschaft und Gesellschaft. Informationssicherheit ist die Voraussetzung einer erfolgreichen Digitalisierung, denn diese kann nur gelingen, wenn Anwender Vertrauen in neue Technologien entwickeln und diese zu ihrem Nutzen sicher einsetzen können.

Künstliche Intelligenz (KI) hat sich in den letzten Jahren zu einem festen Bestandteil moderner IT-Wertschöpfungsketten entwickelt. KI-Systeme werden in zunehmender Breite und Tiefe in betriebliche Abläufe, kritische Infrastrukturen und Verwaltungsprozesse integriert. Mit dieser Entwicklung wächst der Bedarf, die Vertrauenswürdigkeit dieser KI-Systeme gegenüber Nutzenden, Aufsichtsbehörden und sonstigen Adressaten transparent und vergleichbar nachzuweisen.

KI-Systeme zeichnen sich durch Eigenschaften aus, die sich von klassischen IT-Systemen wesentlich unterscheiden: Sie verarbeiten häufig große, heterogene Datenmengen, ihr Verhalten kann sich durch Training oder Anpassung verändern, ihre Ausgaben sind nicht in jedem Fall vollständig nachvollziehbar, und sie sind regelmäßig in komplexe Wertschöpfungsketten aus Modellen, Daten, Plattformen und nachgelagerten Anwendungen eingebettet. Diese Eigenschaften erfordern einen eigenständigen, KIspezifischen Prüfansatz, der die etablierten Ansätze der Informationssicherheit gezielt um KI-spezifische Kriterien ergänzt.

Mit der A5-Prüfarchitektur legt das BSI einen solchen Prüfansatz vor. Die A5-Prüfarchitektur besteht aus zwei Bestandteilen:

- **A5-Kriterien**: eine Sammlung prüfbarer Kriterien zur Beurteilung der Vertrauenswürdigkeit von KI-Systemen, KI-Anwendungen oder Komponenten hiervon;

- **A5-Prüfmethodik nach ISAE 3000**: das in diesem Dokument dargelegte Verfahren zur Prüfung der A5-Kriterien durch unabhängige Prüfer auf Grundlage des ISAE 3000 (Revised).

Das BSI kann unter dem Dach der A5-Prüfarchitektur künftig weitere Prüfmethodiken bereitstellen.

Die A5-Prüfarchitektur richtet sich an Verantwortungsträger, die die Konformität eines Bewertungsobjekts mit den A5-Kriterien durch eine unabhängige Prüfung nachweisen wollen, sowie an die Adressaten der A5-Berichterstattung, insbesondere bestehende und potenzielle Nutzende, deren unabhängige Prüfer sowie Aufsichts- und Regulierungsbehörden.

Aufbau und Inhalt der A5-Kriterien werden in Kapitel 2 dieses Dokuments dargestellt. Die A5-Kriterien selbst sind auf der Homepage des BSI als PDF-Datei und maschinenlesbar als JSON-Datei im OSCAL-Format veröffentlicht.

### 1.2 Begriffsbestimmungen

Für die Zwecke von A5 gelten die folgenden Begriffsbestimmungen rund um KI. Diese lehnen sich an Definitionen aus der Verordnung (EU) 2024/1689 (AI Act in der Fassung der Änderungsverordnung (EU) 2026/1744 (Digital-Omnibus-Verordnung)) sowie der Norm ISO/IEC 22989 an.

**Anbieter:** Natürliche oder juristische Person, Behörde, Einrichtung oder sonstige Stelle, die ein KI-System (vgl. unten) oder ein KI-Modell (vgl. unten) entwickelt oder entwickeln lässt und es unter ihrem eigenen Namen oder ihrer Handelsmarke in Verkehr bringt oder das KI-System unter ihrem eigenen Namen oder ihrer Handelsmarke in Betrieb nimmt, sei es entgeltlich oder unentgeltlich.

<!-- p. 5 -->

**Betreiber:** Natürliche oder juristische Person, Behörde, Einrichtung oder sonstige Stelle, die ein KI-System (vgl. unten) in eigener Verantwortung verwendet, es sei denn, das KI-System wird im Rahmen einer persönlichen und nicht beruflichen Tätigkeit verwendet.

**KI-Modell:** Ein KI-Modell ist die zentrale KI-Komponente (vgl. unten) eines KI-Systems (vgl. unten). Es wird durch KI-Algorithmen auf der Grundlage von Trainingsdaten entwickelt und angepasst und dient dazu, Vorhersagen, Entscheidungen oder Aktionen abzuleiten.

**KI-Komponente:** Ein funktional abgegrenzter Bestandteil eines KI-Systems (vgl. unten), der eigenständig einen oder mehrere KI-bezogene Verarbeitungsschritte ausführt. Eine KI-Komponente kann selbst Bewertungsobjekt sein.

**KI-System:** Ein maschinengestütztes System, das für einen in unterschiedlichem Grad autonomen Betrieb ausgelegt ist und das nach seiner Betriebsaufnahme anpassungsfähig sein kann und das aus den erhaltenen Eingaben für explizite oder implizite Ziele ableitet, wie Ausgaben erstellt werden, etwa Vorhersagen, Inhalte, Empfehlungen oder Entscheidungen, die physische oder virtuelle Umgebungen beeinflussen können.

**Zweckbestimmung und Einsatzkontext:** Die Zweckbestimmung ist die vom Anbieter festgelegte bestimmungsgemäße Verwendung des Bewertungsobjekts, einschließlich des spezifischen Kontexts und der Bedingungen für die Verwendung, wie in der technischen Dokumentation, in Gebrauchsanweisungen oder in sonstigen Begleitinformationen festgelegt. Beim Betreiber tritt an die Stelle der Zweckbestimmung des Anbieters der konkrete Einsatzkontext, in dem das Bewertungsobjekt verwendet wird.

Folgende Begriffsbestimmungen beziehen sich auf A5 und das Bewertungsobjekt.

**A5:** Akronym für „AI Audit and Assurance Assessment Architecture“. Die modulare und zukunftssicher erweiterbare KI-Prüfarchitektur des BSI. A5 definiert Kriterien zur Beurteilung der Vertrauenswürdigkeit von KI-Systemen. Diese A5-Kriterien (vgl. unten) sind zukünftig Bestandteil der Stand-der-Technik-Bibliothek des BSI und können im Rahmen unterschiedlicher Prüfmethodiken verwendet werden, die unter dem Dach von A5 bereitgestellt werden. Das vorliegende Dokument beschreibt die A5-Prüfmethodik (vgl. unten) nach ISAE 3000 als eine solche Prüfmethodik.

**A5-Kriterien:** Die zur Beurteilung der Vertrauenswürdigkeit eines Bewertungsobjekts (vgl. unten) anzuwendenden KI-spezifischen Kriterien. Jedes einzelne Kriterium formuliert eine prüfbare Aussage darüber, was der Verantwortungsträger (vgl. unten) in Bezug auf das Bewertungsobjekt umsetzen soll. Der Aufbau eines Kriteriums ist in Abschnitt 2.3 beschrieben.

**A5-Prüfung:** Eine Prüfung der vom Verantwortungsträger (vgl. unten) erstellten Systembeschreibung (vgl. unten) und der darin beschriebenen Kontrollen (vgl. unten) in Bezug auf die anwendbaren A5-Kriterien, durchgeführt durch einen unabhängigen Prüfer (vgl. unten) in Form einer Prüfung mit hinreichender Sicherheit.

**A5-Prüfmethodik:** Beschreibung der Methodik zur Bestimmung der anwendbaren A5-Kriterien und zur Durchführung von A5-Prüfungen. Das vorliegende Dokument beschreibt die Prüfmethodik für die Durchführung von A5-Prüfungen nach ISAE 3000 (Revised) und ergänzenden Prüfungsstandards.

**Adressaten der A5-Berichterstattung:** Bestehende und potenzielle Nutzende (vgl. unten) des Bewertungsobjekts (vgl. unten), deren unabhängige Prüfer (vgl. unten), Dienstleister dieser Nutzenden sowie Aufsichts- und Regulierungsbehörden, an die sich die A5-Berichterstattung richtet. Die Adressaten verfügen über hinreichende Kenntnisse und ein hinreichendes Verständnis des Bewertungsobjekts, seiner Art und seines vorgesehenen Anwendungsfalls.

<!-- p. 6 -->

**Anwendbare A5-Kriterien:** Diejenige Teilmenge der A5-Kriterien, die auf Grundlage des vom Verantwortungsträger (vgl. unten) gewählten Profils (vgl. unten) nach Maßgabe der A5-Prüfmethodik bestimmt wird und für das konkrete Bewertungsobjekt (vgl. unten) maßgeblich ist.

**Bewertungsobjekt:** Das Bewertungsobjekt kann je nach Einzelfall ein vollständiges KI-System, eine Komponente hiervon, ein Datensatz, ein Modell oder ein sonstiger abgegrenzter Teil eines KI-Systems sein.

**Beschreibung des Bewertungsobjekts:** Die vom Verantwortungsträger (vgl. unten) erstellte Beschreibung des Bewertungsobjekts, einschließlich seiner Identifikation, seines Umfangs und seiner Systemgrenzen, seines Betriebs- und Einsatzkontexts, seines Lebenszyklusbezugs, seiner Funktion sowie seiner KI-spezifischen und datenbezogenen Eigenschaften. Die Beschreibung des Bewertungsobjekts ist Bestandteil der Systembeschreibung (vgl. unten). Die Mindestinhalte für die Beschreibung des Bewertungsobjekts ergeben sich aus Abschnitt 3.4.2.

**Nutzender:** Natürliche oder juristische Person, Behörde, Einrichtung oder sonstige Stelle, die das Bewertungsobjekt bestimmungsgemäß verwendet oder zu verwenden beabsichtigt. Der Begriff umfasst bestehende und potenzielle Nutzende einschließlich solcher, die mit dem Verantwortungsträger in einer vertraglichen Beziehung stehen. Der Begriff Nutzender ist vom Begriff des Betreibers (vgl. oben) zu unterscheiden: Ein Betreiber setzt das Bewertungsobjekt in eigener Verantwortung ein und kann selbst Verantwortungsträger sein; ein Nutzender verwendet das Bewertungsobjekt bestimmungsgemäß, ohne notwendigerweise die Verantwortung des Betreibers zu übernehmen.

**Profil:** Eine definierte Auswahl, Kombination und Ausprägung von A5-Kriterien, welche die Grundmenge der anwendbaren A5-Kriterien für eine A5-Prüfung bestimmt. Diese Auswahl kann ausschließlich einzelne A5-Kriterien, ausschließlich Profilmodule oder eine Kombination aus beiden enthalten. Profile werden vom BSI zentral definiert, gepflegt, freigegeben und veröffentlicht. Der Verantwortungsträger wählt aus den veröffentlichten Profilen dasjenige, das sein Bewertungsobjekt sachgerecht abbildet. Für den Prüfer ist das vom Verantwortungsträger gewählte Profil maßgeblich.

**Profilmodul:** Eine durch das BSI definierte Gruppierung von A5-Kriterien, die als Bestandteil eines Profils verwendet werden kann. Profilmodule können beispielsweise allgemeine Anforderungen, technologische Besonderheiten, Bereitstellungs- oder Betriebskontexte, regulatorische Anforderungen oder konkrete Anwendungsfälle adressieren.

**Rolle:** Die Position, die der Verantwortungsträger in Bezug auf das Bewertungsobjekt innerhalb der KI-Wertschöpfungskette einnimmt. Der Verantwortungsträger kann die Rolle des Anbieters, des Betreibers, eine kombinierte Rolle (Anbieter und Betreiber zugleich) oder eine sonstige Rolle (z. B. Datenlieferant) einnehmen.

**Systembeschreibung:** Sie umfasst die Beschreibung des Bewertungsobjekts sowie die für das Bewertungsobjekt eingerichteten Kontrollen (vgl. unten). Die Beschreibungskriterien der Systembeschreibung ergeben sich aus Abschnitt 3.4.5.1.

**Verantwortungsträger:** Die natürliche oder juristische Person, Behörde, Einrichtung oder sonstige Stelle, die für das Bewertungsobjekt verantwortlich ist und die Konformität mit den anwendbaren A5-Kriterien nachweisen will. Der Verantwortungsträger kann ein Anbieter, ein Betreiber oder eine sonstige verantwortliche Stelle sein. Er ist in der Systembeschreibung konkret zu benennen.

Folgende Begriffsbestimmungen beziehen sich auf Prüfungen und leiten sich aus dem International Standard on Assurance Engagements (ISAE) 3000 (Revised) „Assurance Engagements Other than Audits or Reviews of Historical Financial Information", ISAE 3402 „Assurance Reports on Controls at a Service Organization", dem International Standard on Quality Management (ISQM) 1 „Quality Management for Firms that Perform Audits or Reviews of Financial Statements, or Other Assurance or Related Services Engagements", dem International Ethics Standards Board for Accountants (IESBA) Code of Ethics for Professional Accountants sowie dem Internal Control – Integrated Framework (2013) des Committee of Sponsoring Organizations of the Treadway Commission (COSO) ab.

<!-- p. 7 -->

**Abweichung:** Feststellung des Prüfers, dass die Systembeschreibung, die Ausgestaltung oder die Wirksamkeit der Kontrollen des Verantwortungsträgers nicht den Anforderungen dieser A5-Prüfmethodik entsprechen. Eine oder mehrere Abweichungen können einzeln oder in Kombination wesentlich sein und zur Modifikation der Schlussfolgerung (vgl. unten) führen. Die Voraussetzungen für das Vorliegen einer wesentlichen Abweichung ergeben sich aus Abschnitt 3.4.10.

**Dienstleistungsunternehmen:** Unternehmen, Dienstleister oder andere Dritte, die dem Verantwortungsträger im Zusammenhang mit der Entwicklung oder dem Betrieb des Bewertungsobjekts Leistungen erbringen. Ein Dienstleistungsunternehmen kann ein Subdienstleistungsunternehmen (vgl. unten) sein.

**Erklärung der gesetzlichen Vertreter:** Schriftliche Erklärung der gesetzlichen Vertreter des Verantwortungsträgers über die sachgerechte Darstellung der Kontrollen (vgl. unten) in der Systembeschreibung sowie über die Angemessenheit der Ausgestaltung und, sofern einschlägig, die Wirksamkeit der Kontrollen zum Erfüllen der anwendbaren A5-Kriterien. Die Beschreibungskriterien der Erklärung ergeben sich aus Abschnitt 3.4.5.2.

**Inklusive Methode:** Methode zum Umgang mit Leistungen eines Subdienstleistungsunternehmens (vgl. unten), bei der die korrespondierenden Kontrollen (vgl. unten) beim Subdienstleistungsunternehmen Gegenstand der Systembeschreibung und der Prüfungshandlungen des Prüfers sind. Die Einzelheiten ergeben sich aus Abschnitt 3.4.6.2.

**Internes Kontrollsystem:** Die Gesamtheit der vom Verantwortungsträger eingerichteten Grundsätze, Verfahren und Maßnahmen zur organisatorischen und technischen Umsetzung von Managemententscheidungen mit dem Ziel, die Vertrauenswürdigkeit des Bewertungsobjekts sicherzustellen und die Einhaltung der anwendbaren A5-Kriterien sowie der einschlägigen rechtlichen und regulatorischen Anforderungen zu gewährleisten. Das interne Kontrollsystem umfasst die Komponenten Kontrollumfeld, Risikobeurteilung, Kontrollaktivitäten, Information und Kommunikation sowie Überwachungsaktivitäten. Die A5-Kriterien konkretisieren Anforderungen an diese Komponenten in Bezug auf das Bewertungsobjekt. Kontrollen (vgl. unten) sind Bestandteil des internen Kontrollsystems.

**Korrespondierende Kontrollen bei Nutzenden:** Kontrollen (vgl. unten), von denen der Verantwortungsträger bei der Ausgestaltung seines internen Kontrollsystems ausgegangen ist, dass sie durch Nutzende außerhalb des Verantwortungsträgers implementiert werden. Die korrespondierenden Kontrollen bei Nutzenden sind zusammen mit den Kontrollen des Verantwortungsträgers erforderlich, um die anwendbaren A5-Kriterien mit hinreichender Sicherheit zu erfüllen. Die Einzelheiten ergeben sich aus Abschnitt 3.4.6.1.

**Korrespondierende Kontrollen bei Subdienstleistungsunternehmen:** Kontrollen, die bei einem Subdienstleistungsunternehmen (vgl. unten) eingerichtet sind und von denen der Verantwortungsträger bei der Ausgestaltung seines internen Kontrollsystems ausgegangen ist, dass sie durch das Subdienstleistungsunternehmen implementiert werden. Sie ergeben sich aus der in der Definition des Subdienstleistungsunternehmens beschriebenen Abhängigkeit und sind zusammen mit den Kontrollen des Verantwortungsträgers erforderlich, um die anwendbaren A5-Kriterien mit hinreichender Sicherheit zu erfüllen. Die Einzelheiten ergeben sich aus Abschnitt 3.4.6.2.

**Kontrolle:** Richtlinie oder Verfahren zur Reduzierung der Eintrittswahrscheinlichkeit von Ereignissen oder zur Erkennung eingetretener Ereignisse mit dem Ziel, die Erfüllung der anwendbaren A5-Kriterien aufrechtzuerhalten. Kontrollen bestehen innerhalb jeder der fünf Komponenten des internen Kontrollsystems des Verantwortungsträgers (Kontrollumfeld, Risikobeurteilung, Kontrollaktivitäten, Information und Kommunikation sowie Überwachungsaktivitäten). Eine Kontrolle ist entweder präventiv (darauf ausgelegt, ein unbeabsichtigtes Ereignis oder Ergebnis bei erstmaligem Auftreten zu vermeiden) oder aufdeckend (darauf ausgelegt, ein unbeabsichtigtes Ereignis oder Ergebnis nach dem erstmaligen Auftreten zu erkennen, bevor das übergeordnete Ziel abgeschlossen ist, und Maßnahmen zur Korrektur oder Vermeidung einzuleiten).

<!-- p. 8 -->

**Modifikation der Schlussfolgerung:** Die Änderung einer uneingeschränkten Schlussfolgerung infolge einer oder mehrerer wesentlicher Abweichungen oder infolge der Unmöglichkeit, ausreichende und geeignete Prüfungsnachweise zu erlangen. Die Modifikation führt zu einer eingeschränkten, negativen oder versagten Schlussfolgerung sowie zu einer entsprechenden Anpassung der Berichterstattung.

**Prüfer:** Die für die Durchführung der A5-Prüfung verantwortliche natürliche oder juristische Person. Der Prüfer muss die Anforderungen an Unabhängigkeit, Qualitätsmanagement und Qualifikation gemäß den Abschnitten 3.4.11 Nr. 3 und 3.4.12 dieser A5-Prüfmethodik erfüllen. Ist der Prüfer ein Wirtschaftsprüfer oder eine Wirtschaftsprüfungsgesellschaft, gelten die berufsrechtlichen Anforderungen der Wirtschaftsprüferordnung (WPO) sowie des IESBA Code und ISQM 1. Ist der Prüfer kein Wirtschaftsprüfer, hat er die Einhaltung beruflicher Anforderungen oder gesetzlicher bzw. regulatorischer Vorschriften nachzuweisen, die mindestens ebenso anspruchsvoll sind wie der IESBA Code und ISQM 1.

**Prüfung einer Erklärung:** Prüfungsauftrag, bei dem die gesetzlichen Vertreter des Verantwortungsträgers das interne Kontrollsystem in Bezug auf das Bewertungsobjekt anhand der anwendbaren A5-Kriterien beurteilen und die daraus resultierenden Sachverhaltsinformationen in einer schriftlichen Erklärung (einschließlich Systembeschreibung) darstellen. Der Prüfer prüft, ob die Erklärung frei von wesentlichen Abweichungen ist, und gibt eine Berichterstattung mit hinreichender Sicherheit ab.

**Subdienstleistungsunternehmen:** Dienstleistungsunternehmen, bei dem korrespondierende Kontrollen für die Erfüllung anwendbarer A5-Kriterien erforderlich sind. Die Voraussetzungen, unter denen ein Dienstleistungsunternehmen als Subdienstleistungsunternehmen anzusehen ist, sowie die Anforderungen an dessen Berücksichtigung ergeben sich aus Abschnitt 3.4.6.2.

<!-- p. 9 -->

## 2 Aufbau und inhaltliche Gliederung der Kriterien

### 2.1 Einordnung in die Stand-der-Technik-Bibliothek des BSI

Das BSI veröffentlicht mit der Stand-der-Technik-Bibliothek eine umfassende Sammlung von Sicherheitsvorschriften für unterschiedliche Anwendungsbereiche der Informations- und Cybersicherheit in maschinenlesbarer Form. A5-Kriterien werden zukünftig als Teilmenge in dieser Sammlung abrufbar sein. Grundlage der Stand-der-Technik-Bibliothek ist die Open Security Controls Assessment Language (OSCAL), ein von NIST entwickeltes standardisiertes und maschinenlesbares Framework, das die Effizienz und Konsistenz von Dokumentationen zur Informationssicherheit verbessert und eine Automatisierung über den gesamten Compliance-Lebenszyklus hinweg ermöglicht.

Die Stand-der-Technik-Bibliothek unterscheidet zwischen zwei Katalogarten: Quellkataloge, die als Grundlagendokumente die Bearbeitung und Weiterentwicklung von Vorschriften unterstützen, und Anwenderkataloge, die unmittelbar in Institutionen für die Umsetzung oder Auditierung herangezogen werden können. Beide Katalogarten sind über das öffentliche GitHub-Repository des BSI veröffentlicht und folgen einer einheitlichen technischen sowie strukturellen Systematik.

Die A5-Kriterien orientieren sich an den strukturellen Konventionen der Stand-der-Technik-Bibliothek und werden im OSCAL-Format maschinenlesbar veröffentlicht. Hierdurch ist sichergestellt, dass sich die A5-Kriterien in bestehende OSCAL-basierte Werkzeugketten zur Compliance-Bearbeitung einbinden lassen. Ergänzend stellt das BSI die A5-Kriterien als PDF-Dokument auf seiner Homepage bereit.

Die Einordnung in die Stand-der-Technik-Bibliothek betrifft die Form der zukünftigen Bereitstellung und die technische Anschlussfähigkeit. A5-Kriterien können über die Verwendung im Rahmen der A5-Prüfmethodik hinaus auch unabhängig davon genutzt werden, beispielsweise als Referenz für die Gestaltung interner Kontrollsysteme, für informelle Selbstbewertungen oder als Grundlage für andere Prüfungskontexte (beispielsweise interne Revisionsprüfungen).

### 2.2 Gliederung in Profile, Profilmodule und Kriterien

Die A5-Kriterien umfassen eine Gesamtmenge an Einzelkriterien für unterschiedliche Einsatzkontexte, Technologien und Betriebsmodelle von KI-Systemen oder Komponenten hiervon. Um aus dieser Gesamtmenge die jeweils passende Kriterienauswahl für eine konkrete A5-Prüfung anbieten zu können, sind die A5-Kriterien über Profile und Profilmodule strukturiert. Profile und Profilmodule werden ausschließlich vom BSI definiert, gepflegt, freigegeben und veröffentlicht.

Die Begriffe Profil, Profilmodul und A5-Kriterien sind in Abschnitt 1.2 definiert. Für den Prüfer ist das vom Verantwortungsträger gewählte Profil maßgeblich.

Das BSI kann bei Bedarf bestehende Profile und Profilmodule anpassen oder weitere ergänzen, ohne dass dadurch diese A5-Prüfmethodik berührt wird. Die jeweils gültigen Profile und Profilmodule werden als PDF-Dokument und als JSON-Datei im OSCAL-Format auf der Homepage des BSI veröffentlicht.

Die Anwendung von Profilen im Rahmen einer A5-Prüfung, insbesondere die Bestimmung der für ein konkretes Bewertungsobjekt anwendbaren Kriterienmenge, ist in Abschnitt 3.4.3 geregelt.

### 2.3 Aufbau eines Kriteriums

Die in einem Profil enthaltenen A5-Kriterien sind nach der vom BSI vorgegebenen Gruppierungsstruktur geordnet und gliedern sich in sechs Praktiken:

- Governance, Compliance & Scope (GCS)

<!-- p. 10 -->

- Design, Entwicklung und Integration (DEI)

- Verifikation und Validierung (VAV)

- Deployment (DEP)

- Betrieb und Überwachung (OPS)

- Retirement (RET)

Innerhalb jeder Praktik sind Themen definiert, die einen fachlichen Teilbereich der jeweiligen Praktik abgrenzen. Ein Thema fasst inhaltlich zusammengehörige Kriterien zusammen, etwa „Stakeholder & Impact Scoping" als erstes Thema der Praktik GCS.

Aus dieser Zuordnung ergibt sich die Kennung jedes Kriteriums. Die Kennung bildet die Position des Kriteriums in der Struktur ab: Die erste Ebene bezeichnet die Praktik, die zweite Ebene das Thema innerhalb der Praktik, die dritte Ebene das einzelne Kriterium innerhalb des Themas. So bezeichnet beispielsweise GCS.1.1 das erste Kriterium des ersten Themas der Praktik GCS.

Jedes Kriterium besteht aus folgenden Bestandteilen:

**Titel:** Kurze Bezeichnung, die den Gegenstand des Kriteriums benennt (z. B. „Risikomanagementprozess für Rückverfolgbarkeitsrisiken").

**Kriterientext:** Der verbindliche Inhalt des Kriteriums. Der Kriterientext formuliert eine prüfbare Aussage darüber, was der Verantwortungsträger in Bezug auf das Bewertungsobjekt umsetzen soll. Er folgt einer einheitlichen sprachlichen Struktur aus:

- Ergebnis: Zustand oder die Wirkung, die erreicht werden soll,

- Präzisierung: Detaillierung und Konkretisierung des Ergebnisses durch Eigenschaften, Bedingungen oder Maßstäbe und

- Handlungswort: Form, in der auf das Zielobjekt eingewirkt werden soll.

**Abhängigkeit:** Verweis auf andere A5-Kriterien, deren Erfüllung eine Voraussetzung für die sinnvolle Anwendung des jeweiligen Kriteriums darstellt. Definiert ein Kriterium beispielsweise einen übergeordneten Prozess (z.B. „GCS.1.1 Risikomanagementprozess verankern“), so sind die davon abhängigen Kriterien, die die Anwendung dieses Prozesses auf einzelne Ausprägungen konkretisieren, nur dann sinnvoll beurteilbar, wenn der übergeordnete Prozess eingerichtet ist. Ist das Feld leer, bestehen keine Abhängigkeiten.

**Hinweis zum Kriterium:** Nichtbindende Erläuterungen, die die Auslegung des Kriteriums unterstützen. Die Hinweise konkretisieren mögliche Umsetzungswege und Dokumentationsansätze, begründen jedoch keine eigenständigen Pflichten über den Kriterientext hinaus. Soweit die Hinweise nach Rollen differenzieren (Anbieter, Betreiber), dienen sie der Orientierung für die rollenspezifische Umsetzung.

<!-- p. 11 -->

## 3 Nachweis der Konformität durch eine unabhängige Prüfung

### 3.1 Einführung

Die A5-Prüfarchitektur richtet sich an zwei Zielgruppen: Die A5-Kriterien können einerseits von KI-Anbietern, KI-Betreibern sowie sonstigen Bereitstellern von KI-Komponenten oder Daten zur Ausgestaltung ihres internen Kontrollsystems genutzt werden. Andererseits dient die A5-Prüfarchitektur Adressaten der A5-Berichterstattung, insbesondere Nutzenden, zur Beurteilung der Eignung eines KI-Systems, einer KI-Komponente oder eines sonstigen Objekts für ihren Anwendungsfall.

Der EU AI Act unterscheidet zwei zentrale Rollen: den Anbieter, der ein KI-System entwickelt oder entwickeln lässt und unter eigenem Namen in Verkehr bringt, sowie den Betreiber, der ein KI-System in eigener Verantwortung einsetzt. Eine Organisation kann auch beide Rollen gleichzeitig einnehmen, etwa wenn sie ein KI-System selbst entwickelt und anschließend auch selbst einsetzt. In diesem Fall gelten die Pflichten beider Rollen kumulativ. Darüber hinaus können auch weitere Stellen eine A5-Prüfung anstreben, etwa Bereitsteller vorgelagerter KI-Komponenten oder Datenlieferanten, sofern für deren Leistungen anwendbare A5-Kriterien bestehen.

Während KI-Anbieter, KI-Betreiber und sonstige Stellen sich beim Gestalten ihrer Grundsätze, Verfahren und Maßnahmen an den A5-Kriterien ausrichten können, haben deren Nutzende ein berechtigtes Interesse daran, die Erfüllung dieser Kriterien nachvollziehen zu können. Individuelle Eigenbeurteilungen für jeden Interessenten sind hierfür unwirtschaftlich und bieten unzureichende Verbindlichkeit. Bei Anfragen an verschiedene Anbieter fehlt zudem die Gewährleistung einer konsistenten Detailtiefe, was eine objektive Gegenüberstellung der erhaltenen Informationen erheblich erschwert.

Eine standardisierte Prüfung durch qualifizierte und unabhängige Prüfer, welche regelbasierte Berichte verfassen, die sich für die Weitergabe an aktuelle und potenzielle Nutzende eignen, stellt aus Sicht des BSI eine effiziente und zweckmäßige Herangehensweise dar.

Für die Modularität und bessere Lesbarkeit dieser A5-Prüfmethodik werden im Folgenden zwei übergreifende Begriffe verwendet: Der „Verantwortungsträger" bezeichnet die natürliche oder juristische Person, die für das Bewertungsobjekt verantwortlich ist und die Konformität mit den anwendbaren A5-Kriterien nachweisen will. Dies umfasst KI-Anbieter, KI-Betreiber, Datenlieferanten sowie sonstige Stellen. Das „Bewertungsobjekt" bezeichnet das für die A5-Prüfung abgegrenzte Objekt. Dieses kann je nach Einzelfall ein vollständiges KI-System, eine KI-Komponente, ein Datensatz, ein Modell oder ein sonstiger abgegrenzter Teil eines KI-Systems sein.

Daher legt das BSI in dieser A5-Prüfmethodik seine Anforderungen an einen Nachweis der Konformität sowie an die A5-Berichterstattung gegenüber dem Verantwortungsträger und dessen Nutzenden oder sonstigen vorgesehenen Adressaten dar.

Nutzende sollten die Einhaltung der A5-Kriterien als einen wesentlichen Bestandteil ihrer Beauftragung, Beschaffung oder Nutzung ansehen und dies mit dem Verantwortungsträger, soweit einschlägig, vereinbaren. Sie sollten ihre Entscheidung nicht ausschließlich auf das Vorliegen einer aktuellen A5-Berichterstattung stützen, sondern sich diese vom Verantwortungsträger regelmäßig vorlegen lassen und für ihren Anwendungsfall bewerten.

Das BSI ist an keinem Teil der Prüfung oder Berichterstattung beteiligt. Der Prüfer führt die Prüfung unabhängig von Weisungen des BSI durch. Der Prüfer erbringt seine Tätigkeit gegenüber dem Verantwortungsträger als Auftraggeber, nicht gegenüber Nutzenden oder sonstigen Adressaten der Berichterstattung.

<!-- p. 12 -->

### 3.2 Anzuwendende Prüfungsstandards

Für die Bestimmung der Konformitätsnachweise wurden bewährte nationale sowie internationale Normen und Initiativen als Grundlage herangezogen.

Im Einzelnen sind dies:

1. International Standard on Assurance Engagements (ISAE) 3000 (Revised) „Assurance Engagements Other than Audits or Reviews of Historical Financial Information“,

2. der mit diesem in Einklang stehende deutsche Prüfungsstandard (PS) 860 „IT-Prüfung außerhalb der Abschlussprüfung“ des Instituts der Wirtschaftsprüfer (IDW) oder

3. andere nationale Äquivalente zum ISAE 3000 (Revised).

Für Einzelfragen der Prüfungsdurchführung und Berichterstattung können sinngemäß weitere Prüfungsstandards hinzugezogen werden. Dazu gehören:

1. IDW Prüfungsstandard 861 „Die Prüfung von KI-Systemen" für KI-spezifische prüferische Anforderungen,

2. ISAE 3402 „Assurance Reports on Controls at a Service Organization“ oder nationale Äquivalente zum ISAE 3402,

3. bzw. der mit diesem in Einklang stehende deutsche IDW PS 951n.F. „Die Prüfung des internen Kontrollsystems bei Dienstleistungsunternehmen“.

### 3.3 Verbindung zu anderen Prüfungen

Die A5-Kriterien basieren auf etablierten KI-Standards und Publikationen, weshalb Verantwortungsträger, die diese Standards bereits als Orientierung verwenden, typischerweise über die erforderlichen Grundsätze, Verfahren und Maßnahmen in ihren operativen Abläufen verfügen.

Diese Grundsätze, Verfahren und Maßnahmen dienen häufig als Basis für weitere Prüfungen, die der Verantwortungsträger möglicherweise bereits durchführen lässt. Hierzu zählen insbesondere Prüfungen nach ISAE 3402, IDW PS 951 n.F. oder den US-amerikanischen SOC 1- oder SOC 2-Standards sowie Prüfungen nach dem BSI C5, soweit das Bewertungsobjekt auf einer geprüften Cloud-Infrastruktur betrieben wird. Bei angestrebten Zertifizierungen (beispielsweise ISO/IEC 42001) oder Konformitätsbewertungen nach der Verordnung (EU) 2024/1689 (AI Act) bestehen ebenfalls erhebliche Überschneidungen mit den A5-Kriterien. In solchen Fällen empfiehlt sich eine organisatorische und zeitliche Koordination mit der A5-Prüfung. Dies ermöglicht es Prüfern und Verantwortungsträgern, Dokumentationen parallel für verschiedene Berichtsstandards aufzusetzen, z. B. sowohl für ISAE 3402, SOC 2 oder C5 als auch für die A5-Berichterstattung.

Die organisatorische Koordination ist von der Verwertung von Prüfungsergebnissen Dritter im Rahmen der A5-Prüfung zu unterscheiden. Der bloße Verweis auf die in anderen Standards definierten Kriterien, die eine Ähnlichkeit mit den A5-Kriterien aufweisen, ist nicht ausreichend. Die A5-Prüfung erfordert eine eigenständige Schlussfolgerung des Prüfers mit hinreichender Sicherheit auf Grundlage eigener Prüfungshandlungen. Bei der Bewertung, ob und inwieweit Ergebnisse anderer Prüfungen im Rahmen der A5-Prüfung berücksichtigt werden können, ist die jeweilige Prüfungsart besonders zu beachten. Ergebnisse einer ISO-Zertifizierung sind dabei anders zu bewerten als solche aus einer ISAE-3000-Prüfung.

Bestehende Kontrollen und Nachweise des Verantwortungsträgers müssen nicht allein deshalb neu eingerichtet bzw. erstellt werden, weil sie ursprünglich einem anderen Prüfungs- oder Zertifizierungszweck dienten. Entscheidend ist, dass sie die anwendbaren A5-Kriterien für das konkrete Bewertungsobjekt sachlich abdecken und den Anforderungen dieser A5-Prüfmethodik an die Darstellung in der Systembeschreibung sowie an die Nachweiseignung genügen.

<!-- p. 13 -->

### 3.4 Besondere Anforderungen des BSI

Nachfolgend wird die Anwendung der oben genannten Prüfungsstandards spezifiziert.

#### 3.4.1 Prüfungsauftrag

A5-Prüfungen sind stets in Übereinstimmung mit ISAE 3000 (Revised) oder einem nationalen Äquivalent, etwa dem deutschen Prüfungsstandard IDW PS 860, durchzuführen.

ISAE 3000 (Revised) unterscheidet zwischen Prüfungsaufträgen mit hinreichender Sicherheit und Prüfungsaufträgen mit begrenzter Sicherheit. A5-Prüfungen sind mit hinreichender Sicherheit durchzuführen.

A5-Prüfungen sind als Prüfung einer Erklärung durchzuführen. Der Verantwortungsträger gibt eine Erklärung über die Konformität seines Prüfgegenstandes mit den anwendbaren A5-Kriterien ab. Der Prüfer prüft diese Erklärung und gibt eine Schlussfolgerung mit hinreichender Sicherheit ab.

Eine A5-Prüfung kann als Angemessenheitsprüfung oder als Wirksamkeitsprüfung durchgeführt werden. Nach Auffassung des BSI ist eine Wirksamkeitsprüfung erforderlich, um eine Schlussfolgerung über das wirksame Funktionieren der Kontrollen über einen bestimmten Zeitraum hinweg abzugeben. Eine Angemessenheitsprüfung beschränkt sich demgegenüber auf die Ausgestaltung und Einrichtung der Kontrollen zu einem bestimmten Stichtag. Reine Angemessenheitsprüfungen sind daher nur einmalig bei einem erstmaligen Auftrag zulässig, wenn noch nicht ausreichend Nachweise vorliegen, um eine Schlussfolgerung über die Wirksamkeit der Kontrollen über einen Zeitraum abzugeben. Folgeprüfungen sind als Wirksamkeitsprüfungen auszugestalten.

Die Angemessenheitsprüfung führt zu einer Berichterstattung vom Typ 1, die Wirksamkeitsprüfung zu einer Berichterstattung vom Typ 2.

#### 3.4.2 Beschreibung des Bewertungsobjekts

Gegenstand der Prüfung ist gemäß Abschnitt 3.4.4 die vom Verantwortungsträger erstellte Systembeschreibung einschließlich der darin dargestellten Kontrollen. Die Beschreibung des Bewertungsobjekts ist ein Bestandteil dieser Systembeschreibung (vgl. Abschnitt 3.4.5.1). Dieser Abschnitt legt die Mindestinhalte fest, die der Verantwortungsträger zur Beschreibung des Bewertungsobjekts und seines vorgesehenen Anwendungsfalls in die Systembeschreibung aufzunehmen hat. Diese Mindestinhalte bilden die Grundlage für die Abgrenzung der Systemgrenzen des Bewertungsobjekts.

Das Bewertungsobjekt kann je nach Einzelfall ein vollständiges KI-System, eine KI-Komponente, ein Datensatz, ein Modell oder ein sonstiger abgegrenzter Teil eines KI-Systems sein. Gerade weil das Bewertungsobjekt nicht zwingend das KI-System in seiner Gesamtheit umfassen muss, ist eine präzise Beschreibung nach den nachfolgenden Mindestinhalten erforderlich, um die Systemgrenzen klar abzugrenzen.

Eine sorgfältige Beschreibung des Bewertungsobjekts ist aus Sicht des BSI erforderlich, weil sie

- die Grundlage für eine prüfungsgeeignete Bewertung der Angemessenheit und Wirksamkeit der Kontrollen des Verantwortungsträgers bildet,

- nachvollziehbar macht, welche Komponenten im Prüfungsumfang liegen und welche nicht, und

- dem Verantwortungsträger ermöglicht, das für das Bewertungsobjekt zutreffende Profil und die daraus resultierende Kriterienmenge zuzuordnen.

Der Verantwortungsträger ist verpflichtet, sämtliche nachfolgend aufgeführten Mindestinhalte in der Systembeschreibung darzustellen. Sie sind jeweils nur insoweit anzugeben, wie sie auf die Art und die Strukturebene des Bewertungsobjekts sachlich zutreffen. Ist das Bewertungsobjekt beispielsweise ein Datensatz, entfallen Angaben zu Funktion, Modellarchitektur oder KI-spezifischen Eigenschaften. Soweit einzelne Mindestinhalte auf das Bewertungsobjekt nicht anwendbar sind, hat der Verantwortungsträger dies in der Systembeschreibung darzulegen und zu begründen.

<!-- p. 14 -->

**a) Identifikation des Bewertungsobjekts**

- Name, Version, eindeutige Kennung des Bewertungsobjekts

- Angaben zum Verantwortungsträger (Name, Jurisdiktion, Anschrift)

- Rolle des Verantwortungsträgers (Anbieter, Betreiber, sonstige)

- Position des Verantwortungsträgers in der KI-Wertschöpfungskette (Anbieter, Betreiber, kombiniert)

- vorgelagerte Beziehungen, bzw. von externen Bereitstellern bezogene Komponenten oder Services (Upstream Relationships)

- Strukturebene des Bewertungsobjekts (System, Anwendung, Komponente)

- Angaben zum Verhältnis der aktuellen Version zu vorherigen Versionen, soweit für die Identifikation, Nachvollziehbarkeit und Abgrenzung des Bewertungsobjekts relevant

- relevante Versions- und Updateabhängigkeiten des Bewertungsobjekts, soweit für seine Funktion oder den vorgesehenen Einsatz relevant

**b) Umfang und Systemgrenzen des Bewertungsobjekts**

- Inventar und Herkunft der Bestandteile (Inventory & Provenance)

- KI-Komponenten, einschließlich vorgelagerter Komponenten (z. B. externer KI-Vorleistungen)

- einbezogene Nicht-KI-Komponenten

- ausgeschlossene Komponenten, zur Klarstellung der Grenzen der Prüfung und ihres Ergebnisses sowie zur Vermeidung einer unbeabsichtigten Ausweitung des Prüfungsumfangs

- Schnittstellen und Interaktionen mit Hardware, Software oder anderen KI-Systemen, die nicht Teil des Bewertungsobjekts sind, soweit für dessen Funktion, Abgrenzung oder den vorgesehenen Einsatz relevant

- Bereitstellungs- und Nutzungsformen des Bewertungsobjekts (z. B. eingebettete Komponente, lokale Installation, API, plattformgestützte Bereitstellung), soweit relevant

- vorgesehene technische Laufumgebung sowie Hardwareabhängigkeiten des Bewertungsobjekts, soweit relevant

- systemweite Konfigurationen und Integrationslogiken, soweit für das Verständnis der Funktionsweise des Bewertungsobjekts relevant

**c) Betriebs- und Einsatzkontext des Bewertungsobjekts**

- Zweckbestimmung des Bewertungsobjekts beim Anbieter bzw. konkreter Einsatzkontext beim Betreiber

- anwendbarer Rechts- und Regulierungsrahmen des Bewertungsobjekts, soweit für die Erfüllung der anwendbaren A5-Kriterien relevant, insbesondere die für den Einsatzkontext maßgeblichen datenschutzrechtlichen Vorgaben

- Bereitstellungsmodus (z. B. isoliert, eingebettet, on-premise)

- menschliche Aufsicht (Autonomiegrad, Eingriffs- und Rückfallmechanismen)

- operative Rahmenbedingungen (technische, datenbezogene und nutzungsbezogene Einschränkungen)

<!-- p. 15 -->

- grundlegende Beschreibung der Benutzer- oder Interaktionsoberfläche, soweit für Nutzung, Überwachung oder Eingriffe in den Betrieb relevant

- bekannte Einsatzgrenzen, ausgeschlossene Einsatzbedingungen und vorhersehbare Fehlanwendungen, soweit für den vorgesehenen Anwendungsfall relevant

- Annahmen an die Einsatzumgebung des Bewertungsobjekts, soweit für das Verständnis seines vorgesehenen Einsatzes und seiner Systemgrenzen erforderlich

**d) Lebenszyklusbezug**

- aktuelle Lebenszyklusphase des Bewertungsobjekts, soweit zutreffend

- relevante Lebenszyklusprozesse

- relevante Änderungsmechanismen des Bewertungsobjekts, einschließlich vorab festgelegter Änderungen, soweit diese die Eigenschaften, den vorgesehenen Einsatz oder die Grenzen des Bewertungsobjekts beeinflussen können

- Anpassungs- und Weiterentwicklungsmechanismen des Bewertungsobjekts nach Inbetriebnahme, soweit relevant

**e) Funktion des Bewertungsobjekts**

- Art der Aufgabe(n) (z. B. Klassifikation, Regression, Generierung, Ranking)

- Spezifikation von Ein- und Ausgaben (Typen, Regeln, Einschränkungen)

- Beschreibung der Verarbeitung

- Modellarchitektur auf übergeordneter Ebene

- allgemeine Logik und relevante Funktionsweise des Bewertungsobjekts

- zentrale Designentscheidungen und Annahmen, soweit für Funktion, Einsatzgrenzen oder Bewertung des Bewertungsobjekts relevant

- angestrebte Zielgrößen, Optimierungslogiken oder Qualitätsziele, soweit relevant

- erwartete Art und Qualität der Ausgaben sowie bekannte funktionale Grenzen des Bewertungsobjekts

- grundlegende Fehlercharakteristika und vorhersehbare Fehlfunktionen, soweit bekannt und relevant

**f) KI-spezifische Eigenschaften**

- eingesetzte KI-Technik (z. B. maschinelles Lernen, Deep Learning, symbolische KI)

- Lernparadigma (z. B. supervised, unsupervised, reinforcement)

- Anpassungsverhalten (z. B. statisch, kontinuierlich)

- Nutzung vortrainierter Modelle, Foundation Models, Drittmodelle oder sonstiger KI-Vorleistungen sowie deren Einbindung, Anpassung oder Modifikation, soweit relevant

- Eigenschaften des Modellverhaltens, soweit für die Beschreibung des Bewertungsobjekts relevant

**g) Datenbezogene Eigenschaften**

- Quellen, Erhebung und Kennzeichnung der Trainingsdaten

- Datenherkunft und Datenabstammung (Data Lineage and Provenance)

- Informationen zu Validierungs- und Testdaten sowie deren Governance, soweit relevant

- relevante Merkmale, Umfang und Zusammensetzung der für Training, Validierung und Test verwendeten Datensätze

<!-- p. 16 -->

- Auswahl-, Aufbereitungs-, Bereinigungs- und ggf. Augmentierungsschritte, soweit relevant

- Beziehung und Abgrenzung zwischen Trainings-, Validierungs- und Testdaten, soweit relevant

- bekannte Datenlücken, Unterrepräsentationen oder sonstige relevante Einschränkungen der Datengrundlage, soweit relevant

Die Mindestinhalte für die Beschreibung des Bewertungsobjekts sind jeweils soweit anzugeben, wie sie für das Verständnis des Bewertungsobjekts und die Prüfung der anwendbaren A5-Kriterien relevant sind. Der Detaillierungsgrad muss eine sachgerechte Abgrenzung der Systemgrenzen sowie die Prüfung der eingerichteten Kontrollen mit hinreichender Sicherheit ermöglichen.

Führen wesentliche Änderungen am Bewertungsobjekt während des Prüfungszeitraums dazu, dass die in der Systembeschreibung dargestellte Identifikation und Abgrenzung des Bewertungsobjekts nicht mehr zutrifft, hat der Verantwortungsträger zu beurteilen, ob eine Aktualisierung der Systembeschreibung ausreicht oder ob eine neue Prüfung mit angepasster Beschreibung des Bewertungsobjekts erforderlich ist.

Ergänzend zu den vorstehenden Mindestinhalten gelten die folgenden Regelungen für die Zuordnung der Rolle und die Informationsbeschaffung:

- Soweit der Verantwortungsträger die Rolle des Betreibers einnimmt und ihm für die Beschreibung des Bewertungsobjekts erforderliche Informationen nicht zur Verfügung stehen, hat er diese beim Anbieter einzuholen. Soweit der Verantwortungsträger trotz angemessener Bemühungen bestimmte Informationen vom Anbieter nicht erlangen kann, hat er dies in der Systembeschreibung darzulegen. Der Verantwortungsträger hat darzustellen, welche Ersatznachweise herangezogen wurden (z.B. veröffentlichte Anbieterdokumentation, Model Cards, Prüfberichte des Anbieters, vertragliche Zusicherungen) und welche Informationslücken verbleiben. Der Prüfer würdigt die Auswirkung verbleibender Informationslücken auf seine Schlussfolgerung.

- Die Zuordnung der Rolle richtet sich nach der tatsächlichen Position des Verantwortungsträgers in der KI-Wertschöpfungskette zum Prüfungsstichtag bzw. während des Prüfungszeitraums. Verändert sich die Tätigkeit des Verantwortungsträgers in Bezug auf das Bewertungsobjekt, insbesondere durch wesentliche Änderungen, Anpassungen oder Erweiterungen des Bewertungsobjekts, durch eine Änderung der Zweckbestimmung oder durch die Übernahme zusätzlicher Verantwortlichkeiten, kann dies zu einer Änderung der Rolle führen. Die Zuordnung ist gemäß Abschnitt 3.4.2 a) anzugeben und nachvollziehbar zu begründen. Soweit einschlägig, sind dabei die Regelungen der Verordnung (EU) 2024/1689 in der Fassung der Änderungsverordnung (EU) 2026/1744 (Digital-Omnibus-Verordnung) zur Bestimmung der Anbieter- oder Betreiberrolle zu berücksichtigen.

#### 3.4.3 Anzuwendende Kriterien

Die zu prüfende Kriterienmenge bestimmt sich aus dem für das Bewertungsobjekt gewählten Profil. Aufbau und Funktionsweise von Profilen sind in Abschnitt 2.2 dargestellt. Der Verantwortungsträger wählt aus den vom BSI veröffentlichten Profilen dasjenige, das sein Bewertungsobjekt und dessen vorgesehenen Anwendungsfall sachgerecht abbildet. Sämtliche in einem Profil enthaltenen A5-Kriterien gelten grundsätzlich als anwendbar und sind bindend.

Der Verantwortungsträger kann einzelne A5-Kriterien innerhalb des gewählten Profils unter Begründung als nicht anwendbar kennzeichnen. Begründungen sind auf die Art und das Design des Bewertungsobjekts, auf die Rolle des Verantwortungsträgers in Bezug auf das Bewertungsobjekt oder auf die für das Bewertungsobjekt eingerichteten Kontrollen zu beschränken. A5-Kriterien dürfen insbesondere nicht aus dem Prüfungsumfang ausgeschlossen werden, weil die Kontrollen des Verantwortungsträgers nicht angemessen ausgestaltet waren oder nicht wirksam funktioniert haben, um diese A5-Kriterien zu erfüllen, oder weil der Verantwortungsträger nicht willens oder nicht in der Lage ist, Konformität zu demonstrieren. Verlangt ein Kriterium einen risikobasierten Ansatz und kommt die Risikobewertung des Verantwortungsträgers zu dem Ergebnis, dass keine zu mindernden Risiken vorhanden sind, muss diese Beurteilung bei der Darlegung der Anwendbarkeit des Kriteriums ebenfalls einbezogen werden.

<!-- p. 17 -->

Das gewählte Profil, die hieraus resultierende Kriterienmenge sowie gegebenenfalls die Begründungen für den Ausschluss einzelner A5-Kriterien sind durch den Verantwortungsträger in der Systembeschreibung darzulegen.

#### 3.4.4 Gegenstand und Ziel der Prüfung

Gegenstand der Prüfung ist die vom Verantwortungsträger erstellte Systembeschreibung und die darin beschriebenen Kontrollen. Die Kontrollen sind Bestandteil des für das Bewertungsobjekt eingerichteten internen Kontrollsystems und beziehen sich auf die A5-Kriterien. Die Prüfung erfolgt auf Grundlage einer Erklärung der gesetzlichen Vertreter des Verantwortungsträgers über die Angemessenheit der Kontrollen zum Erfüllen der anwendbaren A5-Kriterien zum zu prüfenden Zeitpunkt (Berichterstattung vom Typ 1) bzw. während des zu prüfenden Zeitraums (Berichterstattung vom Typ 2) und, sofern beauftragt, zusätzlich die Wirksamkeit der Kontrollen während des zu prüfenden Zeitraums (Berichterstattung vom Typ 2).

Ziel der Prüfung ist es, dem Prüfer eine Schlussfolgerung mit hinreichender Sicherheit darüber zu ermöglichen, ob

- die Systembeschreibung das Bewertungsobjekt sowie die hierfür eingerichteten Kontrollen zum Prüfungsstichtag (Berichterstattung vom Typ 1) bzw. während des Prüfungszeitraums (Berichterstattung vom Typ 2) gemäß den Beschreibungskriterien nach Abschnitt 3.4.5.1 dieser A5-Prüfmethodik sachgerecht darstellt;

- die in der Systembeschreibung dargestellten Kontrollen zum Prüfungsstichtag (Berichterstattung vom Typ 1) bzw. während des Prüfungszeitraums (Berichterstattung vom Typ 2) angemessen ausgestaltet und eingerichtet sind, um die anwendbaren A5-Kriterien zu erfüllen;

- sofern beauftragt (Berichterstattung vom Typ 2), die in der Systembeschreibung dargestellten Kontrollen während des Prüfungszeitraums wirksam funktioniert haben, um die anwendbaren A5-Kriterien zu erfüllen.

Berichterstattungen vom Typ 1 sind nur bei einem erstmaligen Auftrag zulässig. Folgeprüfungen sind als Berichterstattung vom Typ 2 auszugestalten. Bei einer Berichterstattung vom Typ 2 soll der zu prüfende Zeitraum mindestens sechs Monate umfassen. Der Prüfungszeitraum ist so zu bemessen, dass unter Berücksichtigung von Art, Häufigkeit und zeitlicher Verteilung der Kontrolldurchführungen ausreichende und geeignete Prüfungsnachweise über deren wirksames Funktionieren erlangt werden können. Ein kürzerer Zeitraum von mindestens drei Monaten ist nur zulässig, wenn der Prüfer unter diesen Voraussetzungen ausreichende Nachweise erlangen kann. Ein Prüfungszeitraum von weniger als drei Monaten ist nicht zulässig. Der Zeitraum sollte zwölf Monate nicht überschreiten. In Ausnahmefällen kann der Zeitraum über zwölf Monate hinausgehen, etwa um eine bessere Abstimmung mit anderen Prüfungen zu ermöglichen. Weicht der Prüfungszeitraum von den vorstehenden Regelwerten ab, hat der Verantwortungsträger den Grund hierfür in der Erklärung der gesetzlichen Vertreter anzugeben und der Prüfer hat die Abweichung und deren Begründung in der Berichterstattung darzustellen. Grundsätzlich wird eine Konsistenz des Prüfungszeitraums empfohlen.

Die Schlussfolgerung des Prüfers über die Ausgestaltung und den Betrieb der Kontrollen des Verantwortungsträgers kann sich auf korrespondierende Kontrollen bei Subdienstleistungsunternehmen und/oder korrespondierende Kontrollen bei Nutzenden beziehen, von denen der Verantwortungsträger bei der Ausgestaltung seiner eigenen Kontrollen ausgegangen ist, um die A5-Kriterien zu erfüllen. Aufgrund geteilter Verantwortlichkeiten zwischen dem Verantwortungsträger, Subdienstleistungsunternehmen und Nutzenden ist es wahrscheinlich, dass korrespondierende Kontrollen zusammen mit den Kontrollen des Verantwortungsträgers erforderlich sind, um bestimmte A5-Kriterien zu erfüllen. Hinsichtlich der korrespondierenden Kontrollen bei Nutzenden sowie bei Subdienstleistungsunternehmen gilt Abschnitt 3.4.6.

<!-- p. 18 -->

Aus Sicht des BSI können Verantwortungsträger, die bereits über eine Systembeschreibung verfügen, diese in Prüfungen gemäß dieser A5-Prüfmethodik erneut nutzen. Eine bereits vorhandene Systembeschreibung, welche die Anforderungen eines anderen Standards erfüllt, ist jedoch gegebenenfalls an die Beschreibungskriterien dieser A5-Prüfmethodik anzupassen.

#### 3.4.5 Anforderungen an die Systembeschreibung und die Erklärung der gesetzlichen Vertreter

##### 3.4.5.1 Systembeschreibung

Die Systembeschreibung des Bewertungsobjekts ist nach den folgenden Beschreibungskriterien aufzustellen.

1.) Die Systembeschreibung hat das Bewertungsobjekt, soweit es am Stichtag (Berichterstattung vom Typ 1) bzw. während des angegebenen Zeitraums (Berichterstattung vom Typ 2) ausgestaltet und eingerichtet war, sachgerecht darzustellen. Sie muss hierzu mindestens folgende Angaben enthalten, damit die vorgesehenen Adressaten eine hinreichende Transparenz über das Bewertungsobjekt und die Erfüllung der anwendbaren A5-Kriterien erhalten:

1. Beschreibung des Bewertungsobjekts gemäß den Mindestinhalten des Abschnitts 3.4.2, einschließlich Bezeichnung, Art und Umfang des Bewertungsobjekts, seines vorgesehenen Anwendungsfalls, der Rolle des Verantwortungsträgers, seiner Systemgrenzen sowie der für seinen vorgesehenen Anwendungsfall wesentlichen Bestandteile, Funktionen, Schnittstellen, Abhängigkeiten und sonstigen maßgeblichen Merkmale; die Darstellung muss in dem für die Prüfung erforderlichen Detaillierungsgrad erfolgen.

2. Das gewählte Profil, die hieraus resultierenden anwendbaren A5-Kriterien, jeweils unter Angabe der Fassung der zugrunde gelegten A5-Kriterien, des gewählten Profils und der verwendeten Profilmodule, sowie die Begründung, soweit einzelne Kriterien als nicht anwendbar eingeordnet wurden.

3. Die für das Bewertungsobjekt eingerichteten Kontrollen, einschließlich des Kontrollumfelds, der Risikobeurteilung, der Kontrollaktivitäten, der Informations- und Kommunikationsprozesse sowie der Überwachungsaktivitäten, soweit diese für die Erfüllung der anwendbaren A5-Kriterien relevant sind.

4. Der Umgang mit bedeutsamen Vorkommnissen (vgl. unten) und Umständen, die Ausnahmen vom Regelbetrieb darstellen, insbesondere Sicherheitsvorfällen, Ausfällen wesentlicher Bestandteile des Bewertungsobjekts sowie sonstigen Vorkommnissen wie erheblichen Fehlfunktionen, unerwartetem Verhalten oder Beeinträchtigungen der Verlässlichkeit des Bewertungsobjekts, soweit diese für die Erfüllung der anwendbaren A5-Kriterien oder den sicheren Betrieb des Bewertungsobjekts relevant sind.

5. Die bei der Ausgestaltung der Kontrollen unterstellten korrespondierenden Kontrollen bei Nutzenden und anderen Stellen, soweit die Erfüllung einzelner anwendbarer A5-Kriterien auch von solchen Kontrollen abhängt. Die Mindestangaben ergeben sich aus Abschnitt 3.4.6.1.

6. Funktionen und Leistungen von Subdienstleistungsunternehmen in Bezug auf die anwendbaren A5-Kriterien. Die Mindestangaben ergeben sich aus Abschnitt 3.4.6.2.

Bei der Prüfung der Wirksamkeit (Berichterstattung vom Typ 2) ist die Systembeschreibung um folgende Inhalte zu ergänzen:

<!-- p. 19 -->

1. wesentliche Änderungen an den für das Bewertungsobjekt eingerichteten Kontrollen in Bezug auf die anwendbaren A5-Kriterien, die während des zu prüfenden Zeitraums durchgeführt wurden; die Änderungen sind als Abweichungen gegenüber dem in der Systembeschreibung dargestellten Zustand der Kontrollen darzustellen;

2. wesentliche Änderungen am Bewertungsobjekt selbst, die während des zu prüfenden Zeitraums eingetreten sind, insbesondere Änderungen an Modellen, Datenquellen, Systemkonfigurationen, eingebundenen Komponenten oder der Verarbeitungslogik, soweit diese die Aussagekraft bereits erlangter Prüfungsnachweise beeinflussen können; die Änderungen sind als Abweichungen gegenüber dem in der Systembeschreibung dargestellten Zustand des Bewertungsobjekts darzustellen;

3. Auftreten von und Umgang mit bedeutsamen Vorkommnissen im zu prüfenden Zeitraum, die Ausnahmen vom Regelbetrieb darstellten und im Verantwortungsbereich des Verantwortungsträgers lagen. Ein Vorkommnis ist typischerweise dann bedeutsam, wenn es zu einem der folgenden Sachverhalte geführt hat:

- vertragliche Vereinbarungen zur Verfügbarkeit oder zu wesentlichen Leistungsmerkmalen des Bewertungsobjekts wurden nicht eingehalten;

- unautorisierte Dritte erhielten Zugriff auf im Zusammenhang mit dem Bewertungsobjekt verarbeitete oder gespeicherte Daten;

- die Integrität verarbeiteter oder gespeicherter Daten oder sonstiger für das Bewertungsobjekt wesentlicher Systembestandteile wurde beeinträchtigt und die dafür eingerichteten Schutzmaßnahmen waren nicht wirksam;

- erhebliche unerwartete Veränderungen des Modellverhaltens, der Ausgabequalität oder der Leistungskennzahlen des Bewertungsobjekts traten auf;

- Vorkommnisse in der Lieferkette des Bewertungsobjekts beeinträchtigten dessen Funktion, Sicherheit oder Vertrauenswürdigkeit.

Als bedeutsam gelten ferner Vorkommnisse, die eine Melde- oder Informationspflicht nach der Verordnung (EU) 2024/1689, nach einschlägigen datenschutzrechtlichen Vorschriften oder nach sonstigen für das Bewertungsobjekt anwendbaren Rechtsvorschriften auslösen, sowie Vorkommnisse, von denen mehrere betroffene Stellen oder Nutzende berührt waren und über die die Betroffenen selbst oder die Öffentlichkeit durch den Verantwortungsträger informiert wurden.

Diese Aufzählung ist nicht abschließend. Der Verantwortungsträger hat im Rahmen seiner Risikobeurteilung eigenständig zu bestimmen, welche weiteren Vorkommnisse für das Bewertungsobjekt und seinen Einsatzkontext als bedeutsam einzustufen sind;

4. sowie die eingeleiteten Maßnahmen des Verantwortungsträgers, um derartigen Vorkommnissen in Zukunft vorzubeugen.

Die Informationen zu den Vorkommnissen und den eingerichteten Schutzmaßnahmen müssen so weit wie möglich transparent gemacht werden, ohne dabei Schwachstellen oder potenzielle Angriffsflächen preiszugeben. Ferner darf die Systembeschreibung die Vertraulichkeit schutzwürdiger Informationen nicht gefährden. Dies gilt insbesondere für Geschäftsgeheimnisse, proprietäre Architektur- und Implementierungsdetails sowie sicherheitsrelevante Informationen. Die Systembeschreibung soll daher keine unnötig kleinteilige Darstellung enthalten, die über das für die Prüfung der anwendbaren A5-Kriterien Erforderliche hinausgeht.

2.) Die Systembeschreibung darf keine Informationen auslassen oder verzerrt darstellen, die für die Erfüllung der anwendbaren A5-Kriterien relevant sind. Dies bedeutet nicht, dass sämtliche Aspekte des Bewertungsobjekts darzustellen sind, die aus Sicht einzelner vorgesehener Adressaten als wichtig erachtet werden können. Zu berücksichtigen ist vielmehr, dass die Systembeschreibung den gemeinsamen Informationsbedürfnissen eines breiteren Kreises vorgesehener Adressaten dient und daher nicht jeden besonderen Informationsbedarf einzelner Adressaten vollständig abdecken muss.

<!-- p. 20 -->

##### 3.4.5.2 Erklärung der gesetzlichen Vertreter

Die gesetzlichen Vertreter des Verantwortungsträgers haben eine schriftliche Erklärung abzugeben, in der sie bestätigen, dass

- die Systembeschreibung das Bewertungsobjekt sowie die hierfür eingerichteten Kontrollen zum Prüfungsstichtag (Berichterstattung vom Typ 1) bzw. während des Prüfungszeitraums (Berichterstattung vom Typ 2) gemäß den Beschreibungskriterien nach Abschnitt 3.4.5.1 dieser A5-Prüfmethodik sachgerecht darstellt;

- die in der Systembeschreibung dargestellten Kontrollen zum Prüfungsstichtag (Berichterstattung vom Typ 1) bzw. während des Prüfungszeitraums (Berichterstattung vom Typ 2) angemessen ausgestaltet und eingerichtet sind, um die anwendbaren A5-Kriterien zu erfüllen;

- sofern beauftragt (Berichterstattung vom Typ 2), die in der Systembeschreibung dargestellten Kontrollen während des Prüfungszeitraums wirksam funktioniert haben, um die anwendbaren A5-Kriterien zu erfüllen.

Der Erklärung sind neben den Beschreibungskriterien folgende Beurteilungsmaßstäbe zugrunde zu legen:

- die Risiken, die der Erfüllung der anwendbaren A5-Kriterien entgegenstehen können, wurden identifiziert;

- die in der Systembeschreibung dargestellten Kontrollen wurden wie dargestellt implementiert und sind, sofern sie wirksam funktionieren, geeignet, diesen Risiken in einer Weise zu begegnen, dass die anwendbaren A5-Kriterien erfüllt werden können;

- sofern eine Berichterstattung vom Typ 2 beauftragt wurde, haben die in der Systembeschreibung dargestellten Kontrollen während des Prüfungszeitraums wirksam funktioniert; dies setzt voraus, dass die Kontrollen entsprechend ihrer Ausgestaltung konsistent angewendet wurden und manuelle Kontrollen von Personen mit der hierfür erforderlichen Kompetenz und Befugnis durchgeführt wurden.

Umfasst die Erklärung der gesetzlichen Vertreter bei einer Berichterstattung vom Typ 2 einen Zeitraum von weniger als sechs Monaten oder von mehr als zwölf Monaten, ist der Grund hierfür in der Erklärung anzugeben.

Die gesetzlichen Vertreter des Verantwortungsträgers müssen über eine hinreichende Grundlage für ihre schriftliche Erklärung verfügen. Im Fall einer Berichterstattung vom Typ 2 kann sich diese Grundlage insbesondere auf laufende oder gesonderte Überwachungsaktivitäten zur Wirksamkeit der Kontrollen stützen. Hierzu gehören das Erkennen und Berichten von Abweichungen an die zuständigen Stellen innerhalb des Verantwortungsträgers sowie die Veranlassung erforderlicher Abhilfemaßnahmen. Zu solchen Überwachungsaktivitäten können auch Beiträge interner Prüfungs- oder vergleichbarer Überwachungsfunktionen sowie Informationen externer Stellen gehören, etwa Rückmeldungen von Nutzenden, Hinweise von Aufsichts- oder Regulierungsbehörden oder sonstige Informationen, die auf Abweichungen oder Verbesserungsbedarf in Bezug auf das Bewertungsobjekt oder die hierfür eingerichteten Kontrollen hindeuten. Die Einrichtung und Aufrechterhaltung der Kontrollen ist nicht auf den Prüfungsstichtag oder den Prüfungszeitraum beschränkt. Der Verantwortungsträger ist verpflichtet, die für das Bewertungsobjekt eingerichteten Kontrollen dauerhaft aufrechtzuerhalten und bei Bedarf an veränderte Umstände anzupassen, insbesondere bei Änderungen am Bewertungsobjekt, an dessen Einsatzkontext oder an der Risikolage. Die Tatsache, dass der Prüfer die Wirksamkeit der Kontrollen prüft, ersetzt nicht die Verantwortung der gesetzlichen Vertreter, selbst eine hinreichende Grundlage für ihre Erklärung zu schaffen.

<!-- p. 21 -->

#### 3.4.6 Berücksichtigung von Nutzenden und Dienstleistungsunternehmen

##### 3.4.6.1 Korrespondierende Kontrollen bei Nutzenden

Der Verantwortungsträger kann bei der Ausgestaltung seines internen Kontrollsystems davon ausgehen, dass bestimmte Kontrollen durch Nutzende oder andere Stellen außerhalb des Verantwortungsträgers implementiert werden. Diese korrespondierenden Kontrollen sind zusammen mit den Kontrollen des Verantwortungsträgers erforderlich, um die anwendbaren A5-Kriterien mit hinreichender Sicherheit zu erfüllen. Der Verantwortungsträger hat in der Systembeschreibung die bei der Ausgestaltung der eigenen Kontrollen unterstellten korrespondierenden Kontrollen bei Nutzenden darzustellen, einschließlich einer Darstellung, welche anwendbaren A5-Kriterien von diesen Kontrollen abhängen.

Die Prüfungshandlungen des Prüfers erstrecken sich nicht auf die tatsächlichen Kontrollen bei Nutzenden, sondern beschränken sich insoweit auf die sachgerechte Darstellung der Annahmen des Verantwortungsträgers über diese korrespondierenden Kontrollen in der Systembeschreibung.

Soweit der Verantwortungsträger selbst Nutzender von Leistungen, Komponenten oder Modellen Dritter ist und für diese Prüfberichte nach dieser A5-Prüfmethodik vorliegen, die korrespondierende Kontrollen bei Nutzenden ausweisen, hat der Verantwortungsträger zu prüfen, welche dieser korrespondierenden Kontrollen auf das Bewertungsobjekt anwendbar sind. Anwendbare korrespondierende Kontrollen sind in die Systembeschreibung aufzunehmen und zu implementieren. Der Prüfer bezieht diese Kontrollen in seine Prüfungshandlungen ein und beurteilt deren Angemessenheit sowie, im Fall einer Berichterstattung vom Typ 2, zusätzlich deren Wirksamkeit. Soweit einzelne korrespondierende Kontrollen auf das Bewertungsobjekt nicht anwendbar sind, hat der Verantwortungsträger dies in der Systembeschreibung darzulegen und zu begründen.

##### 3.4.6.2 Berücksichtigung von Dienstleistungsunternehmen

Soweit erforderlich, lagert der Verantwortungsträger Teile seiner für das Bewertungsobjekt relevanten Entwicklungs-, Bereitstellungs-, Integrations-, Betriebs- oder Unterstützungsprozesse auf Dienstleistungsunternehmen aus oder nimmt entsprechende Leistungen in Anspruch. Der Verantwortungsträger hat zu beurteilen, ob ein Dienstleistungsunternehmen als Subdienstleistungsunternehmen im Sinne dieser A5-Prüfmethodik anzusehen ist, und dies in seiner Systembeschreibung darzustellen.

Ein Dienstleistungsunternehmen ist nach dieser A5-Prüfmethodik als Subdienstleistungsunternehmen anzusehen, wenn die folgenden Voraussetzungen kumulativ vorliegen:

1. die von dem Dienstleistungsunternehmen erbrachten Leistungen sind für das Bewertungsobjekt relevant, eine Leistung ist insbesondere dann relevant, wenn das Dienstleistungsunternehmen mindestens eines der folgenden Merkmale erfüllt:

- es trägt Komponenten, Modelle, Daten oder sonstige Artefakte zum Bewertungsobjekt bei oder stellt diese bereit,

- es hat Zugriff auf Komponenten des Bewertungsobjekts oder auf die von ihm verarbeiteten oder gespeicherten Daten,

- es stellt Infrastruktur oder Plattformen bereit, auf denen das Bewertungsobjekt entwickelt, trainiert, betrieben oder bereitgestellt wird, oder

- es erbringt Leistungen, die für das Verständnis des Bewertungsobjekts, seiner Systemgrenzen, seiner Funktionsweise oder seiner Einbindung in die KI-Wertschöpfungskette relevant sind;

und 2. korrespondierende Kontrollen bei dem Dienstleistungsunternehmen sind in Kombination mit den Kontrollen des Verantwortungsträgers erforderlich, um die anwendbaren A5-Kriterien mit hinreichender Sicherheit zu erfüllen.

<!-- p. 22 -->

Hierzu können insbesondere Anbieter vorgelagerter KI-Modelle oder -Komponenten, Datenlieferanten, Infrastruktur- oder Plattformanbieter, Annotations- oder Labeling-Dienstleister, Integrationspartner sowie sonstige externe Dienstleister gehören.

Für die Berücksichtigung von Subdienstleistungsunternehmen stehen zwei Methoden zur Verfügung:

1. **Inklusive Methode**: Bei der inklusiven Methode sind die für das Bewertungsobjekt und die anwendbaren A5-Kriterien relevanten Kontrollen des Subdienstleistungsunternehmens Gegenstand der Systembeschreibung des Verantwortungsträgers und deren Prüfung. Der Prüfer beurteilt die relevanten Kontrollen des Subdienstleistungsunternehmens auf deren Angemessenheit und, im Fall einer Berichterstattung vom Typ 2, zusätzlich deren Wirksamkeit.

Die Verantwortungsteilung zwischen Verantwortungsträger und Subdienstleistungsunternehmen kann unterschiedlich ausgestaltet sein. Das Subdienstleistungsunternehmen kann die volle Verantwortung für die Ausgestaltung, Einrichtung und Wirksamkeit der in seinem Bereich liegenden Kontrollen tragen und eine eigene Teilsystembeschreibung erstellen. Es kann ebenso ausschließlich für die Durchführung und damit die Wirksamkeit von Kontrollen zuständig sein, deren Ausgestaltung der Verantwortungsträger vorgibt und in seiner Systembeschreibung beschreibt. Zwischen diesen Ausprägungen sind Abstufungen möglich, bei denen das Subdienstleistungsunternehmen in Teilbereichen eigenständig und in anderen nach Vorgaben des Verantwortungsträgers arbeitet.

Das Subdienstleistungsunternehmen hat in jedem Fall eine eigene Erklärung abzugeben. Trägt das Subdienstleistungsunternehmen die Verantwortung für die Ausgestaltung der Kontrollen, umfasst die Erklärung die Angemessenheit der Ausgestaltung und, sofern einschlägig, die Wirksamkeit. Ist das Subdienstleistungsunternehmen ausschließlich für die Durchführung zuständig, beschränkt sich die Erklärung auf die Wirksamkeit der vorgegebenen Kontrollen.

2. **Verwertung eines A5-Prüfberichts des Subdienstleistungsunternehmens**: Soweit das Subdienstleistungsunternehmen über einen eigenen Prüfbericht nach dieser A5-Prüfmethodik verfügt, kann der Verantwortungsträger diesen Bericht heranziehen, sofern die folgenden Voraussetzungen erfüllt sind:

1. der Prüfbericht deckt die nach dieser A5-Prüfmethodik anwendbaren A5-Kriterien ab; dies schließt auch die gegebenenfalls bereits definierten, vom Subdienstleistungsunternehmen zu erfüllenden korrespondierenden Kontrollen ein;

2. bei einer Berichterstattung vom Typ 2: der Prüfbericht des Subdienstleistungsunternehmens ist ebenfalls vom Typ 2 und der Prüfungszeitraum des Berichts deckt den Prüfungszeitraum des Verantwortungsträgers in wesentlichen Teilen ab; bei Abweichungen hat der Prüfer zu beurteilen, ob ergänzende Prüfungshandlungen erforderlich sind;

Die korrespondierenden Kontrollen des Subdienstleistungsunternehmens sind in der Systembeschreibung des Verantwortungsträgers darzustellen. Die Darstellung kann sich auf die im herangezogenen Bericht enthaltenen Informationen stützen.

Der Verantwortungsträger hat den herangezogenen Bericht eigenständig auszuwerten und seine Schlussfolgerungen in der Systembeschreibung darzulegen. Er hat dabei insbesondere zu beurteilen, ob aus dem Bericht hervorgeht, dass die korrespondierenden Kontrollen des Subdienstleistungsunternehmens angemessen ausgestaltet sind und, im Fall einer Berichterstattung vom Typ 2, zusätzlich wirksam funktioniert haben, ob etwaige im Bericht dargestellte Abweichungen Auswirkungen auf die Erfüllung der anwendbaren A5-Kriterien haben und ob die Qualifikation und Unabhängigkeit des Prüfers des Subdienstleistungsunternehmens den Anforderungen dieser A5-Prüfmethodik entsprechen. Der Prüfer hat die Würdigung des Verantwortungsträgers nachzuvollziehen.

<!-- p. 23 -->

Soweit der Prüfungszeitraum des herangezogenen Berichts den Prüfungszeitraum des Verantwortungsträgers nicht vollständig abdeckt, hat der Verantwortungsträger die zeitliche Lücke in der Systembeschreibung zu erläutern und darzulegen, mit welchen Mitteln er sie geschlossen hat. Dabei hat der Verantwortungsträger insbesondere die Dauer der Lücke, die Qualität einer vom Subdienstleistungsunternehmen eingereichten Eigenerklärung, gegebenenfalls vorhandene zusätzliche Prüfnachweise sowie die eigenen laufenden Überwachungsmaßnahmen zu berücksichtigen. Der Prüfer hat die Darstellung des Verantwortungsträgers nachzuvollziehen und zu beurteilen, ob die gewählten Mittel zur Schließung der Lücke angemessen sind.

Soweit ein Nutzender des Verantwortungsträgers den A5-Prüfbericht für eigene Zwecke heranzieht und die zeitliche Abdeckung für diese Zwecke nicht ausreicht, liegt es in der Verantwortung des Nutzenden, mit dem Verantwortungsträger zu klären, wie die verbleibende Lücke geschlossen wird.

Der Verantwortungsträger hat für Subdienstleistungsunternehmen angemessene Überwachungsaktivitäten einzurichten, um die fortbestehende Eignung und Wirksamkeit der von ihnen erbrachten Leistungen und der hierfür vorausgesetzten Kontrollen zu beurteilen. Bei der Verwertung eines A5-Prüfberichts hat der Verantwortungsträger in jedem Fall angemessene Überwachungsaktivitäten einzurichten. Diese umfassen insbesondere die eigenständige Auswertung des herangezogenen Berichts, die Beurteilung etwaiger darin dargestellter Abweichungen und deren Auswirkungen auf das eigene Bewertungsobjekt, den Umgang mit korrespondierenden Kontrollen, die das Subdienstleistungsunternehmen an den Verantwortungsträger formuliert, sowie sonstige Maßnahmen zur laufenden Beurteilung des Subdienstleistungsunternehmens. Bei der inklusiven Methode richten sich Art und Umfang der Überwachungsaktivitäten nach der Verantwortungsteilung zwischen Verantwortungsträger und Subdienstleistungsunternehmen. Bei einmaligen oder abgeschlossenen Leistungen kann sich die Überwachung auf eine einmalige Beurteilung der bezogenen Leistung beschränken. Der Verantwortungsträger bleibt letztlich dafür verantwortlich sicherzustellen, dass das Bewertungsobjekt und die hierfür eingerichteten Kontrollen die anwendbaren A5-Kriterien erfüllen.

Liegen Subdienstleistungsunternehmen vor, hat der Verantwortungsträger in der Systembeschreibung insbesondere die folgenden Informationen offenzulegen:

1. die Art der von dem Subdienstleistungsunternehmen erbrachten Leistungen, einschließlich

- des Namens des Unternehmens, mit dem eine Vertrags- oder Leistungsbeziehung für die erbrachten Leistungen besteht;

- des Sitzes und der Rechtsordnung des Subdienstleistungsunternehmens, soweit für das Verständnis der rechtlichen Rahmenbedingungen der Leistungsbeziehung relevant;

- der Art der Leistungsbeziehung und der Rolle des Subdienstleistungsunternehmens in der KI-Wertschöpfungskette;

- der Bewertung der Komplexität, Einzigartigkeit und Substituierbarkeit der erbrachten Leistungen sowie der daraus resultierenden Abhängigkeit des Verantwortungsträgers von dem Subdienstleistungsunternehmen;

- der Verfügbarkeit einschlägiger Prüfungs- oder Berichterstattungsnachweise, soweit vorhanden;

- der gewählten Methode zur Berücksichtigung des Subdienstleistungsunternehmens (inklusive Methode oder Verwertung eines A5-Prüfberichts);

2. die Arten von korrespondierenden Kontrollen, deren Einrichtung und Durchführung bei dem Subdienstleistungsunternehmen vorausgesetzt wird, um zusammen mit den Kontrollen des Verantwortungsträgers die anwendbaren A5-Kriterien mit hinreichender Sicherheit zu erfüllen;

<!-- p. 24 -->

3. die Kontrollen des Verantwortungsträgers, die zur Auswahl, Einbindung, Steuerung, Überwachung und Beurteilung von Subdienstleistungsunternehmen sowie zur Überwachung der Wirksamkeit der vom Subdienstleistungsunternehmen zu erfüllenden Kontrollen dienen.

#### 3.4.7 Nachweisbeschaffung für die Systembeschreibung

Der Prüfer hat die Systembeschreibung des Verantwortungsträgers zu erhalten, zu lesen und zu beurteilen, ob die im Prüfungsumfang liegenden Teile der Beschreibung sachgerecht dargestellt sind.

Hierbei ist insbesondere zu beurteilen, ob die Systembeschreibung die in Abschnitt 3.4.5.1 festgelegten Beschreibungskriterien enthält und ob die Beschreibung des Bewertungsobjekts, seiner Systemgrenzen sowie der hierfür eingerichteten Kontrollen in dem für die Prüfung erforderlichen Umfang nachvollziehbar und sachgerecht erfolgt ist.

Der Prüfer hat durch geeignete weitere Prüfungshandlungen in Verbindung mit Befragungen zu beurteilen, ob das Bewertungsobjekt sowie die in die Prüfung einbezogenen Kontrollen tatsächlich eingerichtet sind oder im angegebenen Zeitraum angewendet wurden. Diese Prüfungshandlungen umfassen insbesondere Beobachtungen sowie die Durchsicht von Aufzeichnungen und sonstigen Dokumentationen.

Eine Beschreibung ist nur dann als sachgerecht anzusehen, wenn sie entsprechend den Vorgaben dieser A5-Prüfmethodik erstellt wurde. Besondere Aufmerksamkeit ist den Beschreibungskriterien der Systembeschreibung, den Mindestinhalten der Beschreibung des Bewertungsobjekts gemäß Abschnitt 3.4.2 sowie – soweit relevant – der Berücksichtigung von Subdienstleistungsunternehmen und korrespondierenden Kontrollen bei Nutzenden zu widmen.

Sind während des Prüfungszeitraums wesentliche Änderungen an den Kontrollen oder am Bewertungsobjekt selbst eingetreten, hat der Prüfer in Übereinstimmung mit den allgemeinen Grundsätzen des ISAE 3000 (Revised) zu beurteilen, ob und inwieweit bereits erlangte Prüfungsnachweise weiterhin aussagekräftig sind. Bei Änderungen an Kontrollen hat der Prüfer sowohl die vor als auch die nach der Änderung geltende Ausgestaltung in seine Prüfungshandlungen einzubeziehen. Soweit die Änderungen die Aussagekraft bereits erlangter Nachweise beeinträchtigen, hat der Prüfer die betroffenen Prüfungshandlungen zu wiederholen oder ergänzende Prüfungshandlungen durchzuführen.

#### 3.4.8 Beurteilung der Erfüllung von Kriterien

Der Prüfer hat die Erfüllung jedes anwendbaren A5-Kriteriums zu beurteilen. Die Beurteilung erfolgt anhand der vom Verantwortungsträger identifizierten Risiken, die der Erfüllung des jeweiligen Kriteriums entgegenstehen können, sowie der Kombination der dem Kriterium zugeordneten Kontrollen, mit denen diesen Risiken begegnet wird, und deren Zusammenwirken.

Weist ein A5-Kriterium eine Abhängigkeit zu einem anderen A5-Kriterium auf, hat der Prüfer bei der Beurteilung zu berücksichtigen, ob das vorausgesetzte Kriterium erfüllt ist. Ist das vorausgesetzte Kriterium nicht erfüllt, hat der Prüfer zu beurteilen, ob und inwieweit die davon abhängigen Kriterien gleichwohl eigenständig erfüllt werden können. Eine Abweichung bei einem vorausgesetzten Kriterium führt nicht automatisch zu einer Abweichung bei den davon abhängigen Kriterien, beeinträchtigt deren Erfüllung jedoch in der Regel erheblich. Der Prüfer hat dies bei seiner Beurteilung zu berücksichtigen und zu dokumentieren.

Der Verantwortungsträger hat für das Bewertungsobjekt eine eigenständige Systembeschreibung gemäß den Vorgaben dieser A5-Prüfmethodik zu erstellen. Soweit der Verantwortungsträger dabei auf bestehende Dokumentationen, Kontrollen oder Nachweise aus anderen Prüfungs- oder Zertifizierungskontexten zurückgreift, hat er sicherzustellen, dass die anwendbaren A5-Kriterien gleichwohl vollständig abgedeckt werden. Ein Verweis auf andere Prüfungsergebnisse oder Zertifizierungen ersetzt nicht die eigenständige Darstellung in der Systembeschreibung.

<!-- p. 25 -->

Der Prüfer hat den Verantwortungsträger über festgestellte Lücken zu informieren, soweit die in der Systembeschreibung dargestellten Kontrollen einzelne anwendbare A5-Kriterien oder einzelne Aspekte solcher Kriterien nicht vollständig abdecken.

Soweit der Verantwortungsträger für nicht abgedeckte Aspekte Nachweise über zusätzliche, tatsächlich eingerichtete, aber bislang nicht in der Systembeschreibung dargestellte Kontrollen erbringen kann, hat er diese Kontrollen in die Systembeschreibung aufzunehmen oder die bestehenden Kontrollbeschreibungen entsprechend anzupassen.

Stellt der Prüfer fest, dass eine wesentliche Abweichung im Sinne von Abschnitt 3.4.10 vorliegt, hat er seine Schlussfolgerung in der Berichterstattung hinsichtlich der betroffenen A5-Kriterien zu modifizieren. Die Modifikation der Schlussfolgerung erfolgt durch eine Einschränkung oder – soweit die festgestellte Abweichung so weitreichend ist, dass eine Einschränkung nicht ausreicht – durch eine Versagung der Schlussfolgerung.

#### 3.4.9 Nachweisbeschaffung für die Angemessenheit der Ausgestaltung

Der Prüfer hat zu beurteilen, ob die Kontrollen des Verantwortungsträgers zur Erfüllung der anwendbaren A5-Kriterien angemessen ausgestaltet sind. Eine Kontrolle ist angemessen ausgestaltet, soweit sie, einzeln oder in Kombination mit anderen Kontrollen, bei zufriedenstellender Befolgung hinreichende Sicherheit bietet, dass den identifizierten Risiken, die der Erfüllung der zugeordneten A5-Kriterien entgegenstehen, wirksam begegnet wird. Bei der Beurteilung der Angemessenheit hat der Prüfer insbesondere zu berücksichtigen:

1. ob die Kontrolle (gegebenenfalls im Zusammenwirken mit anderen Kontrollen) die identifizierten Risiken und die Aspekte der zugeordneten A5-Kriterien auf allen Ebenen abdeckt;

2. soweit ein Kriterium einen risikobasierten Ansatz verlangt: ob die Risikobeurteilung des Verantwortungsträgers sachgerecht durchgeführt wurde, insbesondere hinsichtlich der Vollständigkeit und Richtigkeit der identifizierten Bedrohungen und Schwachstellen im Vergleich zur eigenen Risikobeurteilung des Prüfers;

3. die Häufigkeit oder den Zeitpunkt der Durchführung der Kontrolle;

4. die Befugnis und fachliche Kompetenz der für die Durchführung der Kontrolle verantwortlichen Person, insbesondere deren hierarchische Stellung, Rolle innerhalb der Organisation und etwaige Pflichtenkollisionen;

5. die innerhalb der Kontrolle durchgeführten Aufgaben sowie deren Präzision und Sensitivität, insbesondere die Ergebnisse von Überprüfungen und darauf bezogenen Folgemaßnahmen;

6. ob die bei der Durchführung der Kontrolle verwendeten Informationen verlässlich sind;

7. ob die Kontrolle angemessen an veränderte Umstände angepasst wird, etwa bei organisatorischen Veränderungen oder neuen Risiken, Bedrohungen und Schwachstellen;

8. ob die Kontrolle so eingerichtet ist, wie in der Systembeschreibung zum Prüfungsstichtag (Berichterstattung vom Typ 1) bzw. während des Prüfungszeitraums (Berichterstattung vom Typ 2) dargestellt.

<!-- p. 26 -->

#### 3.4.10 Beurteilung von Abweichungen

Der Umgang mit festgestellten Abweichungen in Bezug auf die Systembeschreibung, die Ausgestaltung der Kontrollen oder deren Wirksamkeit ist in den Prüfungsstandards geregelt. Stellt der Prüfer eine Abweichung fest, hat er insbesondere die folgenden Prüfungshandlungen durchzuführen, um zu beurteilen, ob die Abweichung wesentlich ist und zur Modifikation der Schlussfolgerung führt:

- Befragung des Managements des Verantwortungsträgers zu den Ursachen der festgestellten Abweichung;

- Würdigung des Umgangs des Verantwortungsträgers mit der festgestellten Abweichung;

- Prüfung, ob vergleichbare Abweichungen durch die Überwachungsaktivitäten des Verantwortungsträgers identifiziert wurden und welche Korrekturmaßnahmen daraufhin veranlasst wurden;

- Prüfung, ob kompensierende Kontrollen angemessen ausgestaltet sind und, sofern eine Berichterstattung vom Typ 2 vorliegt, zusätzlich wirksam funktioniert haben, um den aus der Abweichung resultierenden Risiken in einer Weise zu begegnen, dass die anwendbaren A5-Kriterien mit hinreichender Sicherheit erfüllt werden können.

Gelangt der Prüfer zu dem Ergebnis, dass

1. die Systembeschreibung des Verantwortungsträgers das Bewertungsobjekt und die hierfür eingerichteten Kontrollen nicht in allen wesentlichen Belangen sachgerecht darstellt,

2. die den anwendbaren A5-Kriterien zugeordneten Kontrollen nicht in allen wesentlichen Belangen angemessen ausgestaltet sind, um den identifizierten Risiken zu begegnen und die anwendbaren A5-Kriterien mit hinreichender Sicherheit zu erfüllen,

3. Kontrollen zwar angemessen ausgestaltet, aber nicht wie in der Systembeschreibung dargestellt eingerichtet sind,

4. im Fall einer Berichterstattung vom Typ 2 die geprüften Kontrollen nicht in allen wesentlichen Belangen wirksam funktioniert haben, um die anwendbaren A5-Kriterien mit hinreichender Sicherheit zu erfüllen, oder

5. der Prüfer keine ausreichenden und geeigneten Prüfungsnachweise erlangen kann (Sonderfall des Hemmnisses),

dann liegt eine wesentliche Abweichung vor und die Schlussfolgerung ist zu modifizieren. In diesem Fall hat die Berichterstattung einen gesonderten Abschnitt mit einer klaren Darstellung aller Gründe für die Modifikation zu enthalten.

Die durchgeführten Prüfungshandlungen und deren Ergebnisse, einschließlich aller identifizierten Abweichungen, sind in der Berichterstattung darzustellen, unabhängig davon, ob die Schlussfolgerung modifiziert wird. Diese Informationen sollen es den vorgesehenen Adressaten ermöglichen, die Auswirkungen der festgestellten Abweichungen auf ihre Risikobeurteilung einzuschätzen.

Der Berichterstattung sind hierzu insbesondere folgende Zusatzinformationen des Verantwortungsträgers beizufügen:

- sofern die Abweichung durch den Verantwortungsträger selbst entdeckt wurde, wann und im Rahmen welcher Maßnahmen dies erfolgt ist;

- sofern die Abweichung bereits in einer früheren Berichterstattung dargestellt wurde, ein Verweis auf diese Berichterstattung sowie eine Erläuterung, warum die Abweichung noch nicht durch wirksame Korrektur- und Präventionsmaßnahmen behoben wurde;

- geplante oder bereits eingeleitete Korrektur- und Präventionsmaßnahmen zur Beseitigung der Ursachen der Abweichung und zur Verhinderung vergleichbarer Abweichungen in der Zukunft, einschließlich des Zeitpunkts, zu dem diese Maßnahmen voraussichtlich abgeschlossen oder wirksam umgesetzt sein werden.

<!-- p. 27 -->

Diese Zusatzinformationen sind nicht Gegenstand der Prüfung. Der Prüfer gibt hierzu keine Schlussfolgerung ab. Sie sind in einem gesondert gekennzeichneten Abschnitt der Berichterstattung darzustellen, beispielsweise unter der Überschrift „Ergänzende Informationen des Verantwortungsträgers".

#### 3.4.11 Berichterstattung

Die Berichterstattung richtet sich sinngemäß nach den Anforderungen von ISAE 3402.53. Die Einzelheiten ergeben sich aus den nachfolgenden Regelungen.

Die Berichterstattung hat die folgenden Bestandteile zu umfassen:

1. Prüfungsbericht des unabhängigen Prüfers über hinreichende Sicherheit

1. Umfang

In diesem Abschnitt hat der Prüfer auf die Systembeschreibung und die Erklärung der gesetzlichen Vertreter des Verantwortungsträgers Bezug zu nehmen.

Enthält die Systembeschreibung einen Hinweis auf die Erforderlichkeit korrespondierender Kontrollen bei Nutzenden oder anderen Stellen, ist zu erklären, dass der Prüfer weder die Angemessenheit der Ausgestaltung noch – im Fall einer Berichterstattung vom Typ 2 – die Wirksamkeit dieser korrespondierenden Kontrollen beurteilt hat und dass die anwendbaren A5-Kriterien nur dann erfüllt werden können, wenn diese korrespondierenden Kontrollen zusammen mit den Kontrollen des Verantwortungsträgers angemessen ausgestaltet sind und – soweit einschlägig – wirksam funktionieren.

Werden Leistungen durch Subdienstleistungsunternehmen erbracht, sind die Art der von den Subdienstleistungsunternehmen erbrachten Tätigkeiten sowie die gewählte Methode gemäß Abschnitt 3.4.6.2 entsprechend der Systembeschreibung darzustellen. Wurde die inklusive Methode angewendet, ist zu erklären, dass die Systembeschreibung des Verantwortungsträgers auch die korrespondierenden Kontrollen des Subdienstleistungsunternehmens umfasst und sich die Prüfungshandlungen des Prüfers auch auf diese korrespondierenden Kontrollen erstreckt haben. Wurde ein A5-Prüfbericht des Subdienstleistungsunternehmens herangezogen, ist zu erklären, dass der Prüfer diesen Bericht nach allgemeinen beruflichen Grundsätzen gewürdigt hat und welchen Zeitraum der herangezogene Bericht abdeckt.

2. Verantwortlichkeit des Verantwortungsträgers

Es ist zu erklären, dass der Verantwortungsträger verantwortlich ist für:

- die Erstellung der Systembeschreibung und der Erklärung der gesetzlichen Vertreter, einschließlich der Vollständigkeit, Richtigkeit und Art der Darstellung;

- die Bereitstellung, den Betrieb oder die sonstige verantwortete Nutzung des in der Systembeschreibung dargestellten Bewertungsobjekts;

- die Wahl des zugrunde gelegten Profils und die hieraus folgende Bestimmung der anwendbaren A5-Kriterien;

- die Identifikation der Risiken, die der Erfüllung der anwendbaren A5-Kriterien entgegenstehen können; und

- die Ausgestaltung, Einrichtung, Aufrechterhaltung, Überwachung und Dokumentation der Kontrollen, die angemessen gestaltet sind und, im Fall einer Berichterstattung vom Typ 2, zusätzlich wirksam funktionieren, um den identifizierten Risiken zu begegnen und die anwendbaren A5-Kriterien zu erfüllen.

<!-- p. 28 -->

3. Unabhängigkeit und Qualitätsmanagement des Prüfers

Es ist zu erklären, dass der Prüfer

- die Unabhängigkeitsanforderungen und sonstigen berufsethischen Anforderungen des International Code of Ethics for Professional Accountants (including International Independence Standards) des International Ethics Standards Board for Accountants (IESBA Code) einhält, der auf den Grundprinzipien Integrität, Objektivität, fachliche Kompetenz und Sorgfalt, Vertraulichkeit und berufliches Verhalten beruht;

- den International Standard on Quality Management (ISQM) 1 oder andere berufliche Anforderungen oder gesetzliche bzw. regulatorische Vorschriften anwendet, die mindestens ebenso anspruchsvoll sind wie ISQM 1; und

- die ergänzenden Anforderungen an die Qualifikation des Prüfungsteams gemäß Abschnitt 3.4.12 dieser A5-Prüfmethodik eingehalten hat.

Ist der Prüfer ein Wirtschaftsprüfer oder eine Wirtschaftsprüfungsgesellschaft, gelten ergänzend die berufsrechtlichen Anforderungen der Wirtschaftsprüferordnung (WPO). Ist der Prüfer kein Wirtschaftsprüfer, sind die angewandten beruflichen Anforderungen oder gesetzlichen bzw. regulatorischen Vorschriften zu benennen, die mindestens ebenso anspruchsvoll sind wie der IESBA Code und ISQM 1.

4. Verantwortlichkeit des Prüfers

Es ist zu erklären, dass die Verantwortung des Prüfers darin besteht, auf Grundlage der durchgeführten Prüfungshandlungen eine Schlussfolgerung darüber abzugeben, ob die Systembeschreibung des Verantwortungsträgers das Bewertungsobjekt und die hierfür eingerichteten Kontrollen in allen wesentlichen Belangen sachgerecht darstellt, ob die Kontrollen zur Erfüllung der anwendbaren A5-Kriterien in allen wesentlichen Belangen angemessen ausgestaltet sind und – im Fall einer Berichterstattung vom Typ 2 – zusätzlich in allen wesentlichen Belangen wirksam funktioniert haben.

5. Inhärente Beschränkungen

Es ist auf die inhärenten Beschränkungen von Kontrollen hinzuweisen. Im Fall einer Berichterstattung vom Typ 2 ist zusätzlich auf das Risiko hinzuweisen, dass die Beurteilung der Wirksamkeit von Kontrollen für vergangene Zeiträume nicht ohne Weiteres auf zukünftige Zeiträume übertragbar ist.

6. Prüfungsurteil

Das Prüfungsurteil des Prüfers hat sich an den in Abschnitt 3.4.4 festgelegten Prüfungszielen auszurichten.

7. Vorgesehene Adressaten und Zweckbindung der Nutzung

Es ist anzugeben, für welche bestimmten Adressaten die Berichterstattung bestimmt ist. Vorgesehene Adressaten im Sinne dieser A5-Prüfmethodik sind Nutzende des Bewertungsobjekts (bestehende und potenzielle), deren unabhängige Prüfer, Dienstleister dieser Nutzenden sowie Aufsichts- und Regulierungsbehörden, soweit sie über hinreichende Kenntnisse und ein hinreichendes Verständnis verfügen in Bezug auf:

- Bezeichnung, Art und Umfang des Bewertungsobjekts;

- die Art des Bewertungsobjekts und seines vorgesehenen Anwendungsfalls;

- die Interaktion des Bewertungsobjekts mit Nutzenden, Subdienstleistungsunternehmen und sonstigen beteiligten Stellen;

- interne Kontrollen und deren Grenzen;

<!-- p. 29 -->

- korrespondierende Kontrollen bei Nutzenden und deren Zusammenwirken mit den Kontrollen des Verantwortungsträgers zur Erfüllung der anwendbaren A5-Kriterien;

- Verantwortlichkeiten der Nutzenden oder sonstiger beteiligter Stellen und deren Einfluss auf die sachgerechte Nutzung des Bewertungsobjekts;

- die A5-Kriterien; und

- die Risiken, die der Erfüllung der anwendbaren A5-Kriterien entgegenstehen können, sowie die Art und Weise, wie Kontrollen diesen Risiken begegnen.

8. Allgemeine Auftragsbedingungen

Es ist auf die Auftragsbedingungen zu verweisen, für Wirtschaftsprüfer in Deutschland typischerweise auf Grundlage der Allgemeinen Auftragsbedingungen für Wirtschaftsprüfer und Wirtschaftsprüfungsgesellschaften. Dieser Abschnitt hat auch Informationen zu anwendbaren Haftungsregelungen zu enthalten, da diese für die bestimmten Adressaten der Berichterstattung von Bedeutung sein können. Die Haftung des Prüfers richtet sich bei Prüfungen außerhalb gesetzlicher Vorbehaltsaufgaben grundsätzlich nach zivilrechtlichen Bestimmungen und kann durch vertragliche Vereinbarungen näher ausgestaltet werden. Solche Vereinbarungen können individuell oder durch die Einbeziehung vorformulierter Vertragsbedingungen getroffen werden. Auf eine bestehende Haftungsvereinbarung ist in der Berichterstattung hinzuweisen.

2. Erklärung der gesetzlichen Vertreter

Schriftliche Erklärung der gesetzlichen Vertreter des Verantwortungsträgers in Übereinstimmung mit den Anforderungen nach Abschnitt 3.4.5.2 dieser A5-Prüfmethodik.

**3. Darstellung der Systembeschreibung**

Darstellung des Bewertungsobjekts und der hierfür eingerichteten Kontrollen in Übereinstimmung mit den Beschreibungskriterien nach Abschnitt 3.4.5.1 dieser A5-Prüfmethodik. Die Darstellung hat die Versionsnummer der angewendeten A5-Kriterien und der angewendeten A5-Prüfmethodik eindeutig anzugeben.

4. Kontrollen des Verantwortungsträgers, Prüfungshandlungen des Prüfers und Ergebnisse

Darstellung der Kontrollen des Verantwortungsträgers in Bezug auf die anwendbaren A5-Kriterien, der vom Prüfer durchgeführten Prüfungshandlungen und der Ergebnisse. Die Prüfungshandlungen sind in beiden Berichtstypen darzustellen, also sowohl bei Berichterstattung vom Typ 1 als auch bei Berichterstattung vom Typ 2.

Bei der Beschreibung der Prüfungshandlungen hat der Prüfer insbesondere darzustellen:

- die Art der durchgeführten Prüfungshandlungen (z. B. Befragung, Beobachtung, Durchsicht oder Nachvollzug) in einer hinreichenden Detailtiefe, damit die vorgesehenen Adressaten die Auswirkungen auf ihre Risikobeurteilung einschätzen können. Dies umfasst die Angabe von Funktion und Rolle der Personen des Verantwortungsträgers, an die Anfragen gerichtet wurden, sowie abstrakte Beschreibungen der Dokumente oder elektronischen Dateien, auf die sich der Prüfer zur Erlangung von Prüfungsnachweisen gestützt hat;

- den Umfang der Prüfungshandlungen, einschließlich der Angabe, ob die geprüften Elemente die Gesamtheit oder eine Auswahl (Stichprobe) aus der Grundgesamtheit darstellen. Auch wenn eine Angabe der genauen Anzahl der Elemente der Grundgesamtheit und der Stichprobengröße für jede einzelne Prüfungshandlung nicht erforderlich ist, hat der Prüfer zumindest den allgemeinen Ansatz zur Bestimmung des Prüfungsumfangs darzustellen, etwa durch Offenlegung von Stichprobengrößen für Bereiche von Elementen der Grundgesamtheit oder der Häufigkeit einer Kontrolle.

<!-- p. 30 -->

Die Ergebnisdarstellung hat für jedes im gewählten Profil enthaltene A5-Kriterium einen der folgenden Zustände auszuweisen:

- geprüft, keine Abweichung festgestellt;

- geprüft, Abweichung festgestellt (mit Darstellung nach Abschnitt 3.4.10);

- ausreichende und geeignete Prüfungsnachweise nicht erlangbar (mit Darstellung nach Abschnitt 3.4.10);

- als nicht anwendbar begründet (mit Verweis auf die Begründung in der Systembeschreibung nach Abschnitt 3.4.3).

Sofern für ein Kriterium keine Abweichungen identifiziert wurden, kann sich die Darstellung der Ergebnisse auf den Zustand „geprüft, keine Abweichung festgestellt" beschränken.

Wurden Abweichungen festgestellt, hat der Prüfer den Umfang der Prüfungshandlungen darzustellen, der zur Feststellung dieser Abweichungen geführt hat, einschließlich der Stichprobengröße, soweit Stichproben eingesetzt wurden, sowie Anzahl und Art der festgestellten Abweichungen. Abweichungen sind auch dann darzustellen, wenn der Prüfer auf Grundlage der durchgeführten Prüfungshandlungen zu dem Ergebnis gelangt ist, dass die betroffenen anwendbaren A5-Kriterien gleichwohl erfüllt wurden.

**5. Ergänzende Informationen des Verantwortungsträgers**

Der Verantwortungsträger kann diesen Bestandteil nutzen, um weitere Informationen darzustellen, insbesondere Stellungnahmen zu festgestellten Abweichungen oder Zuordnungen von Kontrollen zu anderen Standards. Diese Informationen sind nicht Gegenstand der Prüfung; der Prüfer gibt hierzu keine Schlussfolgerung ab.

#### 3.4.12 Qualifikation des Prüfers

Nach ISAE 3000 (Revised) hat der Prüfer vor Annahme eines Auftrags festzustellen, dass die beruflichen Pflichten, für Prüfer in Deutschland insbesondere nach § 43 WPO, einschließlich der Unabhängigkeitspflicht, eingehalten werden.

Auf Grundlage seines Verständnisses des Prüfungsgegenstands hat der Prüfer zu beurteilen, ob die mit dem Auftrag betrauten Mitglieder des Prüfungsteams über die zur Durchführung der Prüfung erforderliche fachliche Kompetenz, ein hinreichendes Verständnis des relevanten fachlichen und technischen Umfelds sowie die erforderlichen Fähigkeiten verfügen. Ferner hat der Prüfer zu beurteilen, ob die für die Durchführung des Auftrags erforderliche Erfahrung mit den einschlägigen fachlichen, methodischen und regulatorischen Anforderungen im Prüfungsteam vorhanden ist oder in geeigneter Weise sichergestellt werden kann.

Das BSI vertritt die Auffassung, dass Prüfungen nach den A5-Kriterien und dieser A5-Prüfmethodik erhöhte Anforderungen an die fachliche Qualifikation und praktische Erfahrung des Prüfers und des Prüfungsteams stellen. Die nachfolgend genannten Qualifikationen und Erfahrungen dienen als Indikatoren dafür, dass diese Anforderungen erfüllt sind. Über diese Qualifikationen und Erfahrungen müssen diejenigen Mitglieder des Prüfungsteams verfügen, die nach dem International Standard on Quality Management (ISQM) 1 oder dem damit in Einklang stehenden deutschen Qualitätssicherungsstandard des IDW für die laufende Überwachung der Auftragsabwicklung und die abschließende Durchsicht der Auftragsergebnisse verantwortlich sind, sowie mindestens ein Mitglied des Prüfungsteams, das Prüfungshandlungen durchführt.

Hierzu zählen insbesondere:

- mindestens drei Jahre relevante Berufserfahrung mit IT-Prüfungen,

oder eine der folgenden Qualifikationen bzw. Zertifizierungen:

<!-- p. 31 -->

- Information Systems Audit and Control Association (ISACA) – Certified Information Systems Auditor (CISA),

- Information Systems Audit and Control Association (ISACA) – Certified Information Security Manager (CISM),

- Information Systems Audit and Control Association (ISACA) – Certified in Risk and Information Systems Control (CRISC),

- ISO/IEC 27001 Lead Auditor oder ein vom BSI zertifizierter ISO-27001-Auditor für Audits auf der Basis von BSI IT-Grundschutz,

und eine der folgenden Qualifikationen bzw. Zertifizierungen:

- ISO 42001 Lead Auditor: Artificial Intelligence Management System (AIMS),

- ISACA Advanced in AI Audit (AAIA),

- CSA AI Control Matrix – STAR AI Controls Auditor

- oder dokumentierte Mitwirkung an abgeschlossenen Prüfungs- oder Bewertungsaufträgen mit KI-Bezug.

Soweit die Beurteilung der Erfüllung anwendbarer A5-Kriterien technische Fachkompetenz erfordert, die über die im Prüfungsteam vorhandene Kompetenz hinausgeht, kann der Prüfer auf die Arbeit eines Sachverständigen zurückgreifen. Die Voraussetzungen richten sich nach ISAE 3000 (Revised) Tz. 52 bzw. den entsprechenden Regelungen des IDW. Der Einsatz von Sachverständigen ist im Prüfungsbericht offenzulegen.

Der Prüfer muss auf Verlangen des Auftraggebers in angemessener Weise darlegen können, dass das Prüfungsteam über die erforderlichen Qualifikationen verfügt.

Die Bestätigung der Erfüllung der Qualifikationsanforderungen erfolgt im Abschnitt „Unabhängigkeit und Qualitätsmanagement des Prüfers“ des Prüfungsberichts (Bestandteil 1 der Berichterstattung).

### 3.5 Umgang mit Aktualisierungen der A5-Prüfmethodik nach ISAE 3000

Das BSI plant, diese A5-Prüfmethodik regelmäßig zu aktualisieren, um sowohl den allgemeinen technischen Fortschritt als auch die kontinuierliche Weiterentwicklung der zugrunde liegenden Standards zu berücksichtigen.

Das BSI räumt Verantwortungsträgern sowie Prüfern eine angemessene Vorlaufzeit ein, um die durch Aktualisierungen der A5-Prüfmethodik erforderlichen Anpassungen am Prüfgegenstand, an den hierfür eingerichteten Kontrollen sowie an der Prüfungsdurchführung vorzunehmen.

Die Berichterstattung hat die Versionsnummer der angewendeten A5-Kriterien und der angewendeten A5-Prüfmethodik eindeutig anzugeben. Eine nach Veröffentlichung einer aktualisierten Fassung der A5-Kriterien oder der A5-Prüfmethodik erstellte Berichterstattung, die auf einer früheren Fassung beruht, hat dies kenntlich zu machen, sofern die Prüfung innerhalb der vom BSI eingeräumten Vorlaufzeit begonnen oder abgeschlossen wurde.

Bei Folgeprüfungen und bei der Würdigung zurückliegender Berichterstattungen ist die dort benannte Fassung der A5-Kriterien, des Profils und der Profilmodule zugrunde zu legen. Ist eine benannte Fassung nicht mehr verfügbar, ist dies in der Berichterstattung auszuweisen und nicht durch die jeweils geltende Fassung zu ersetzen.
