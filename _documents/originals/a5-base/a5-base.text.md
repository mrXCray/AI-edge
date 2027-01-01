[Original](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5_Horizontales-Trustworthiness-Basismodul.pdf?__blob=publicationFile&v=6) · [PDF](a5-base.original.pdf) · Markdown version made with pymupdf4llm 2.3, headings restored from the PDF outline, hyphenation repaired by a script. Cover, table of contents and running headers are omitted.

# A5 – Horizontales Trustworthiness Basismodul

<!-- p. 2 -->

## Änderungshistorie

|**_Version_**|**_Datum_**|**_Name_**|**_Beschreibung_**|
|---|---|---|---|
|1.0|11.12.2026|T 24|Erstveröffentlichung|

_Tabelle 1: Änderungshistorie_

Bundesamt für Sicherheit in der Informationstechnik Postfach 20 03 63 53133 Bonn E-Mail: aisecurity@bsi.bund.de Internet: https://www.bsi.bund.de © Bundesamt für Sicherheit in der Informationstechnik 2026

<!-- p. 6 -->

## 1 Einleitung

### 1.1 Über A5

Die Vertrauenswürdigkeit von KI-Systemen ist zu einer zentralen Voraussetzung für deren verantwortungsvollen Einsatz geworden, sowohl aus technischer und organisatorischer als auch aus regulatorischer Sicht. Für Entscheiderinnen und Entscheider geht es dabei um die Verlässlichkeit, Sicherheit und Rechtskonformität von KI-Anwendungen, für Entwicklerinnen und Entwickler um die Grundlage robuster, nachvollziehbarer und beherrschbarer Systeme. Unzureichend abgesicherte KI kann nicht nur zu fehlerhaften oder verzerrten Ergebnissen führen, sondern auch erhebliche Risiken für Sicherheit, Grundrechte und gesellschaftliche Akzeptanz bergen. Mit der KI-Verordnung der Europäischen Union, dem Cyber Resilience Act sowie weiteren regulatorischen Rahmenwerken sind die Anforderungen an vertrauenswürdige KI nicht länger ausschließlich Best Practice, sondern werden zunehmend zu einer messbaren und nachweispflichtigen Voraussetzung für die Zulässigkeit und Marktfähigkeit vieler KI-Systeme.

Die Prüfarchitektur „AI Audit and Assurance Assessment Architecture“ (A5) richtet sich an alle Akteure entlang der KI-Wertschöpfungskette, von Anbietern über Betreiber bis hin zu den mit Entwicklung, Betrieb und Aufsicht betrauten Einheiten. Ziel ist es, eine strukturierte Orientierung für die Entwicklung, Bereitstellung und den Betrieb fairer, sicherer und regelkonformer KI-Systeme zu bieten und damit einen belastbaren Beitrag zur Vertrauenswürdigkeit von KI über deren gesamten Lebenszyklus zu leisten.

### 1.2 Charakter und Aufbau

Das vorliegende „A5 - Horizontales Trustworthiness Basismodul“ bildet das Fundament des A5 und ist horizontal über alle Dimensionen der Vertrauenswürdigkeit und Technologien hinweg angelegt. Im Gegensatz zu spezialisierten, vertikal ausgerichteten Modulen, die einzelne Anwendungsbereiche oder einzelne Trustworthiness-Dimensionen vertiefen, schafft das Basismodul einen übergreifenden und einheitlichen Rahmen, der die grundlegenden organisatorischen und technischen Maßnahmen für vertrauenswürdige KI-Systeme bündelt. Es ist an den Stand der Technik der Künstlichen Intelligenz des BSI angelehnt und greift einschlägige anerkannte Standards und Frameworks in ihrer jeweils aktuellen Fassung (Stand: Dezember 2026) auf, sodass die Kriterien sowohl regulatorisch anschlussfähig als auch praktisch tragfähig bleiben.

Charakteristisch für das Basismodul ist die durchgängige Verankerung übergeordneter Prozesse, die als gemeinsame Grundlage für eine Vielzahl nachgelagerter Anforderungen dienen. So bestehen beispielsweise mit dem Risikomanagementprozess oder dem Qualitätsmanagementprozess übergreifende Parentprozesse, deren grundlegende Verfahrensschritte, etwa die Identifikation, Analyse, Bewertung, Mitigation und Überprüfung von Risiken, gleichermaßen für die davon abhängigen Anforderungen gelten. Die einzelnen Childkriterien greifen diese Parentprozesse auf und konkretisieren sie für bestimmte Dimensionen der Vertrauenswürdigkeit, ohne die grundlegende Verfahrenslogik jeweils erneut vollständig auszuformulieren. Auf diese Weise entsteht ein konsistentes und wiederverwendbares Gefüge, das Redundanzen vermeidet und die Nachvollziehbarkeit der Zusammenhänge zwischen den Anforderungen stärkt.

A5-Kriterien sind nach einer Gruppierungsstruktur geordnet und umfassen die Bereiche Governance, Compliance und Scope, Design, Entwicklung und Integration, Verifikation und Validierung, Deployment, Betrieb und Überwachung sowie Retirement. Jedes Kriterium benennt den Verantwortungsträgern sowie etwaige Abhängigkeiten zu anderen Kriterien und enthält ergänzende Hinweise, die nach Anbieter- und Betreiberrolle differenziert sind. Diese Hinweise verstehen sich als Orientierungshilfe zur Umsetzung und beschreiben mögliche Maßnahmen, ohne diese abschließend vorzuschreiben.

<!-- p. 7 -->

### 1.3 Dimensionen der Vertrauenswürdigkeit

Das Basismodul adressiert die für vertrauenswürdige KI relevanten Dimensionen horizontal und integriert sie in die übergreifenden Prozesse und Maßnahmen. Die nachfolgenden Beschreibungen erläutern, welche Aspekte die jeweilige Dimension umfasst und bilden den konzeptionellen Hintergrund, auf dem die Kriterien aufbauen.

Übergreifend werden Aspekte der **AI Governance** adressiert, die einen geregelten organisatorischen Rahmen für Entwicklung, Bereitstellung und Betrieb von KI schaffen und diejenigen Anforderungen bündeln, die nicht unmittelbar einer einzelnen Dimension der Vertrauenswürdigkeit zugeordnet sind.

**Data Quality und Data Governance** beziehen sich auf die Sicherstellung der Datenqualität, auf Data-Governance-Prozesse sowie auf weitere Vorgaben im Umgang mit Daten im Kontext von KI. Hierzu zählen insbesondere die Achtung der Privatsphäre, die Qualität und Integrität der Daten sowie ein geregelter Datenzugriff über den gesamten Datenlebenszyklus.

**Transparency und Explainability** beziehen sich auf die Transparenz maschinenbasierter Entscheidungsfindung, auf die Transparenz gegenüber Nutzenden sowie auf die Rückverfolgbarkeit von Methoden und Entscheidungen von der Konzeption bis zum Betrieb des Systems. Dies umfasst die Traceability und Rückverfolgbarkeit, die Erklärbarkeit von Modellentscheidungen und das Modellverhalten sowie die Kommunikation mit Endnutzenden und weiteren Stakeholdern.

**Human Agency und (Human) Oversight** beziehen sich jeweils auf menschliches Handeln sowie auf Aufsichtskonzepte, etwa Human in the Loop, Human on the Loop oder Human in Command. Im Mittelpunkt stehen die Wahrung der menschlichen Entscheidungsfindung sowie die menschliche Aufsicht über das KI-System.

**Robustness** bezieht sich auf die Widerstandsfähigkeit und Zuverlässigkeit von KI-Systemen gegenüber Fehlern, Störungen und unerwarteten Eingaben. Hierzu zählen die technische Robustness, beispielsweise gegenüber Adversarial Attacks, Data Drift und Edge Cases, die Stabilität der Genauigkeit unter Störungen, die Zuverlässigkeit und Reproduzierbarkeit der Ergebnisse, Fallback-Pläne und allgemeine Sicherheit im Sinne von Safety sowie Fehlertoleranz und Resilienz. In engem Zusammenhang steht der Schutz des KI-Systems vor unbefugten Zugriffen, Manipulation und Angriffen, einschließlich der Cybersecurity-Aspekte wie Model Poisoning, Model Evasion, Model Stealing und Membership Inference, der Gewährleistung von Vertraulichkeit, Integrität und Verfügbarkeit, des System- und Berechtigungsmanagements sowie sicherer Entwicklungs- und Betriebsprozesse.

**Performance** bezieht sich auf die Performancefähigkeit des KI-Systems im Hinblick auf definierte Zielmetriken. Dazu zählen Genauigkeit, Precision, Recall, F1-Score oder weitere fachspezifische Metriken, die Effizienz hinsichtlich Latenz, Durchsatz und Ressourcenverbrauch sowie die Erfüllung funktionaler Performanceanforderungen im definierten Einsatzkontext.

**Record-Keeping und Logging** bezieht sich auf die (automatische) Aufzeichnung von Ereignissen und deren Aufbewahrung, sodass eine belastbare Grundlage für Nachvollziehbarkeit, Fehleranalyse, Sicherheitsüberwachung und regulatorische Nachweise geschaffen wird.

**Monitoring** bezieht sich auf die Überwachung des KI-Systems nach dem Inverkehrbringen beziehungsweise während des Betriebs. Hierzu zählen die Erkennung von Model Drift, Data Drift und Concept Drift, das Performance-Monitoring gegen definierte Kennzahlen und Schwellenwerte sowie die Detektion von Vorfällen und die Reaktion auf Anomalien.

**Bias** bezieht sich auf das Vermeiden von ungerechtfertigter Voreingenommenheit und Diskriminierung sowie auf Inklusion und Diversität als Ziel.

**Accountability** bezieht sich auf die Verantwortung und Rechenschaftspflicht für KI-Systeme und deren Ergebnisse. Hierzu zählen die Auditierbarkeit, die Minimierung und Meldung negativer Auswirkungen, die Dokumentation von Trade-offs und Kompromissen sowie Rechtsschutz und Rechtsbehelf.

<!-- p. 8 -->

## 2 Governance, Compliance und Scope (GCS)

Im Folgenden werden Maßnahmen aufgeführt, die einen geregelten Rahmen für die Governance von KI in der Einrichtung schaffen sollen, indem sie Geschäftsziele und Nutzungskontext klären, Verantwortlichkeiten, Rollen und Richtlinien festlegen sowie übergreifende Vorgaben zu Risiko, Qualität, Sicherheit und menschlicher Aufsicht über den gesamten KI-Lebenszyklus verankern.

### GCS.1 Stakeholder & Impact Scoping

#### GCS.1.1 Risikomanagementprozess verankern

**Kriterium:** Verantwortungsträger soll Risikomanagementprozess bestehend aus der Identifikation, Analyse, Bewertung nach Schwere, Eintrittswahrscheinlichkeit, Priorität und Unsicherheit, Minderung/Mitigation durch technische und organisatorische Maßnahmen, Behandlung von Restrisiken, Überprüfung der Wirksamkeit der Mitigation/Minderung, Überprüfung der KI-Risiken sowie Dokumentation und adressatengerechte Offenlegung der Restrisiken an relevante Stakeholder verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter**: Ziel ist es, ein belastbares Risikomanagement über den gesamten Lebenszyklus sicherzustellen. Risiko-Eigentümer können Reviews mindestens jährlich und anlassbezogen durchführen. Ergänzend dazu ist es zweckmäßig, zusätzliche Bewertungsanforderungen zu dokumentieren und in die Risikobewertung zu integrieren; Änderungen wie neue Features, Modellanpassungen oder erneutes Training können einbezogen werden.

**Betreiber:** Ziel ist es, dass Risiken im Einsatzkontext fortlaufend adressiert werden. Dazu können Risiko-Eigentümer regelmäßige und anlassbezogene Reviews durchführen; Änderungen im Nutzungskontext wie Erweiterung des Zwecks oder veränderte Nutzergruppen können einbezogen werden. Ergänzend dazu können Anbieterinformationen zu Systemgrenzen, Performancefähigkeit und erneutem Training genutzt und zusätzliche regulatorische oder vertragliche Bewertungsanforderungen dokumentiert und integriert werden. Nachvollziehbare Nachweise der Bewertungen einschließlich Entscheidungen und Maßnahmen sind empfehlenswert.

<!-- p. 9 -->

#### GCS.1.2 Risikomanagementprozess für Rückverfolgbarkeitsrisiken

**Kriterium:** Verantwortungsträger soll Risikomanagementprozess für Risiken im Kontext einer mangelnden Rückverfolgbarkeit des KI-Systems verankern.

**Abhängigkeit:** GCS.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Risiken aus mangelnder Rückverfolgbarkeit fundiert verstanden und priorisiert werden, damit Wirksamkeit, Produktqualität und Verantwortlichkeit gesichert werden können. Dazu können Risiken und ihre Ursachen identifiziert und Risikoverantwortungen zugewiesen werden; relevante Risikoquellen können z. B. mangelndes Vertrauen von Nutzenden, unklare Rechenschaft, das Verschleiern von Bias oder Sicherheitsschwachstellen, die Nichteinhaltung regulatorischer Vorgaben sowie Interoperabilitätsprobleme umfassen. Der Verwendungszweck kann bei der Bewertung berücksichtigt werden. Ergänzend dazu können Ergebnisse und Annahmen nachvollziehbar dokumentiert werden.

**Betreiber:** Ziel ist es, dass die vom Anbieter bereitgestellte Dokumentation auf Vollständigkeit und Anwendbarkeit geprüft und eine eigene Risikoanalyse bezüglich der Rückverfolgbarkeit operativer Prozesse durchgeführt werden kann. Dazu kann die Identifikation von Lücken in der Anbieterdokumentation gehören sowie die Bewertung von Risiken, die durch unzureichende Protokollierung eigener Aktivitäten entstehen. Relevante Risikoquellen können z. B. eine erschwerte Beweisführung bei Audits, die Unfähigkeit zur Rekonstruktion von Systementscheidungen gegenüber Betroffenen, ineffiziente Fehlerbehebung oder mangelnde Nachvollziehbarkeit bei Konfigurationsänderungen umfassen. Ergänzend dazu können die Ergebnisse in die Etablierung eigener, kontextspezifischer Dokumentations- und Protokollierungspflichten für den Betrieb einfließen.

<!-- p. 10 -->

#### GCS.1.3 Risikomanagementprozess für Erklärbarkeitsrisiken

**Kriterium:** Verantwortungsträger soll Risikomanagementprozess für Risiken im Kontext mangelnder Erklärbarkeit des KI-Systems verankern.

**Abhängigkeit:** GCS.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Risiken aus mangelnder Erklärbarkeit gezielt verstanden, bewertet und steuerbar gemacht werden, sodass Entwicklung, Qualitätssicherung und nachgelagerte Nutzung auf einer belastbaren Risikogrundlage erfolgen können. Dazu können relevante Risiken und ihre Ursachen identifiziert und Risikoverantwortungen zugewiesen werden; der konkrete Verwendungszweck kann berücksichtigt werden. Risikoquellen können z. B. mangelndes Vertrauen von Nutzenden, fehlendes Verständnis der Ausgaben oder fehlerhafte Entscheidungen aufgrund unzureichenden Verständnisses umfassen. Ergänzend dazu können Ergebnisse und Annahmen nachvollziehbar dokumentiert werden.

**Betreiber:** Ziel ist es, dass Risiken aus mangelnder Erklärbarkeit im konkreten Einsatzumfeld bewertet und gesteuert werden können, um Fehlentscheidungen und Vertrauensverlust zu vermeiden. Dazu kann die Übernahme und kontextspezifische Ergänzung der Anbieter-Risikoanalyse gehören; einsatzspezifische Risiken können identifiziert werden, z. B. unzureichendes Verständnis der Ausgaben bei den eigenen Nutzergruppen, fehlerhafte Entscheidungen aufgrund falsch interpretierter Ergebnisse oder mangelndes Vertrauen betroffener Personen. Ergänzend dazu können die Ergebnisse nachvollziehbar dokumentiert und in das betriebliche Risikomanagement überführt werden.

<!-- p. 11 -->

#### GCS.1.4 Risikomanagementprozess für Human-Agency und Human-Oversight-Risiken

**Kriterium:** Verantwortungsträger soll Risikomanagementprozess für Risiken im Zusammenhang mit Human-Agency und Human-Oversight verankern.

**Abhängigkeit:** GCS.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Risiken aus einer Einschränkung der Human Agency und einer unzureichenden Human Oversight systematisch erkannt, bewertet und dokumentiert werden, damit Produktqualität, Sicherheit und eine verantwortungsvolle Nutzung strukturiert abgesichert werden können. Dazu können Risiken und Ursachen identifiziert sowie Risikoverantwortungen zugewiesen werden. Risikoquellen können am Verwendungszweck ausgerichtet werden, beispielsweise Automation Bias und übermäßige Abhängigkeit, mangelnde Nachvollziehbarkeit von Entscheidungen, unklare Rechenschaft und Urheberschaft für Ausgaben, Vortäuschung menschlicher Züge, erhöhte Fehleranfälligkeit ohne menschliche Erkennung sowie fehlerhafte bzw. unsachgemäße Nutzung durch unzureichend qualifiziertes Personal. Ergänzend dazu können die Ergebnisse nachvollziehbar dokumentiert und fortgeschrieben werden. Dazu können risikoorientiert unterschiedliche Autonomiegrade und Aufsichtsmodelle, etwa Human-in-the-Loop, Human-on-the-Loop oder Human-in-Command, vorgesehen und dokumentiert werden.

**Betreiber:** Ziel ist es, dass Risiken aus der Einschränkung der Human Agency und der fehlenden Human Oversight im eigenen Einsatzkontext realistisch eingeschätzt, beherrscht und zielgerichtet gesteuert werden können sowie Verantwortlichkeiten klar verankert werden. Dazu kann die Anbieter-Risikoanalyse als Ausgangspunkt übernommen und für den konkreten Betrieb bewertet und ergänzt werden; einsatzspezifische Risiken können identifiziert werden, beispielsweise Automation Bias und übermäßige Abhängigkeit in den jeweiligen Nutzergruppen, unklare Rechenschaft in der eigenen Organisation, Vortäuschung menschlicher Züge oder unklare Urheberschaft, mangelnde Nachvollziehbarkeit für betroffene Personen, fehlende Erkennung von Fehlern im Betrieb sowie unsachgemäße Nutzung durch das konkrete Personal einschließlich Qualifikationsdefiziten. Ergänzend dazu können Ergebnisse dokumentiert, Verantwortlichkeiten zugewiesen und Maßnahmen zur Stärkung der menschlichen Handlungsfähigkeit (Human Agency) und Aufsicht (Human Oversight) abgeleitet werden. Für den konkreten Einsatzkontext kann unter Berücksichtigung der identifizierten Risiken ein geeignetes Autonomie- und Aufsichtsmodell ausgewählt und regelmäßig überprüft werden.

<!-- p. 12 -->

#### GCS.1.5 Risikomanagementprozess für Performancerisiken

**Kriterium:** Verantwortungsträger soll Risikomanagementprozess für Risiken durch unzureichende Performance des KI-Systems verankern.

**Abhängigkeit:** GCS.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Risiken unzureichender Performance im Hinblick auf den vorgesehenen Verwendungszweck systematisch verstanden und adressierbar gemacht werden. Dazu können Risikoquellen berücksichtigt werden, z. B. fehlerhaftes Modelltraining, falsche Modellwahl sowie ungeeignete Optimierungs- und Validierungsstrategie8n; auch eine schlechte Auswahl von Metriken und Tests kann einbezogen werden. Grenzen im Training können adressiert werden, z. B. unzureichende Datenqualität oder -menge, unzureichende Validierungs- oder Testdaten und Overfitting. Darüber hinaus können Limitierungen durch Hardware bei Training und Inferenz sowie Risiken aus Änderungen der Systemzusammensetzung, insbesondere durch Neutraining oder Online-Learning, bewertet werden. Ergänzend dazu können Ergebnisse nachvollziehbar dokumentiert werden.

**Betreiber:** Ziel ist es, dass Risiken unzureichender Performance im konkreten Einsatzkontext realistisch eingeschätzt und gezielte Schutzmaßnahmen abgeleitet werden können. Dazu kann die Übernahme und kontextbezogene Ergänzung der Anbieteranalyse gehören; einsatzspezifische Risiken können identifiziert werden, z. B. abweichende Datenverteilungen in der Produktion, Hardware-Limitierungen der eigenen Infrastruktur, veränderte Nutzungsmuster oder Risiken durch Online-Learning im Einsatzumfeld. Abweichungen zu Anbieterannahmen können dokumentiert werden. Ergänzend dazu können Ergebnisse in das betriebliche Risiko- und Qualitätsmanagement überführt werden.

<!-- p. 13 -->

#### GCS.1.6 Risikomanagementprozess für Robustnessrisiken

**Kriterium:** Verantwortungsträger soll Risikomanagementprozess für Risiken durch unzureichende Robustness des KI-Systems verankern.

**Abhängigkeit:** GCS.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Risiken aus Fehlfunktionen oder Ausfällen frühzeitig verstanden und priorisiert werden, um gezielte Schutz- und Qualitätsmaßnahmen ableiten zu können. Dazu können Risikoquellen berücksichtigt werden, z. B. unzureichende Robustness, Kritikalität von Verwendungszweck und Anwendungsbereich, funktionale Gründe für (Teil-)Ausfälle, missbräuchliche Nutzung außerhalb des Verwendungszwecks sowie Input-/Output-Schnittstellen. Die möglichen Folgen für Grundrechte sowie Eigentum und Sachen können dargestellt werden. Ergänzend dazu können Ergebnisse nachvollziehbar dokumentiert und fortgeschrieben werden.

**Betreiber:** Ziel ist es, dass Risiken aus Fehlfunktionen oder Ausfällen im konkreten Einsatzumfeld bewertet, ergänzt und wirksam in Betrieb und Vorsorge überführt werden können. Dazu kann die Überprüfung der Anbieteranalyse auf Kontextpassung gehören; einsatzspezifische Risiken können identifiziert werden, z. B. Kritikalität im konkreten Anwendungsbereich, potenzielle Schäden an Grundrechten sowie Eigentum und Sachen, Wahrscheinlichkeit fehlerhafter oder missbräuchlicher Nutzung durch das konkrete Personal sowie Risiken aus angebundenen Systemkomponenten. Ergänzend dazu können Abweichungen zu Anbieterannahmen dokumentiert und Ergebnisse in Risiko- und Notfallmanagement überführt werden.

<!-- p. 14 -->

#### GCS.1.7 Risikomanagementprozess für Biasrisiken

**Kriterium:** Verantwortungsträger soll Risikomanagementprozess für Biasrisiken im Zusammenhang mit dem beabsichtigten Zweck des KI-Systems verankern.

**Abhängigkeit:** GCS.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Biasrisiken systematisch erkannt, bewertet und priorisiert werden, sodass wirksame Minderungsmaßnahmen frühzeitig geplant und nachgelagerte Akteure fundiert informiert werden können. Dazu können wesentliche Risikoquellen unter Beachtung des Verwendungszwecks berücksichtigt werden, z. B. historischer Bias, Stichproben- und Modellbias, Attributionsfehler oder impliziter Bias; dies umfasst auch Nutzerinteraktionen, Bestätigungsfehler, Missinterpretationen von Ergebnissen, unzureichende Berücksichtigung relevanter Nutzergruppen und Benachteiligungen geschützter Gruppen. Risiken können strukturiert abgestuft, priorisiert und Risikoverantwortungen zugewiesen werden. Ergänzend dazu können Ergebnisse nachvollziehbar dokumentiert und für nachgelagerte Akteure bereitgestellt werden. Weiterführende Informationen zu Bias im Kontext des Katalogs können Veröffentlichungen des BSI, bspw. Bias in der künstlichen Intelligenz, entnommen werden.

**Betreiber:** Ziel ist es, dass Biasrisiken im konkreten Einsatzkontext verlässlich adressiert und nachvollziehbar dokumentiert werden können. Dazu kann die kontextbezogene Ergänzung der vom Anbieter dokumentierten Risikoanalyse gehören; einsatzspezifische geschützte Gruppen und zusätzliche Biasrisiken können identifiziert werden. Kontextspezifische Quellen können berücksichtigt werden, z. B. veränderte Nutzergruppen, kulturelle oder regionale Besonderheiten sowie einsatzspezifische Auswirkungen auf betroffene Personen. Eigenmächtige Erweiterungen des Verwendungszwecks können vermieden und bei Bedarf eine Abstimmung mit dem Anbieter herbeigeführt werden. Ergänzend dazu können die Ergebnisse nachvollziehbar dokumentiert in das betriebliche Risikomanagement überführt werden. Weiterführende Informationen zu Bias im Kontext des Katalogs können Veröffentlichungen des BSI, bspw. Bias in der künstlichen Intelligenz, entnommen werden.

<!-- p. 15 -->

### GCS.2 Governance, Rollen & Policies festlegen

#### GCS.2.1 Risikomanagementrichtlinien dokumentieren

**Kriterium:** Verantwortungsträger soll Richtlinie und Anweisungen für Risikomanagementverfahren bestehend aus Geltungsbereich und Geschäftsbezug, Rollen und Verantwortlichkeiten einschließlich Risiko-Eigentümerschaft, Risikokategorien und Szenarien, Bewertungsmethodik mit Risikomatrix, Erkennungsmaßnahmen und deren Erfolgsraten, Kriterien für die Akzeptanz von Restrisiken sowie Vorgaben zu Kommunikation und regelmäßiger Überprüfung der Richtlinie dokumentieren.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, eine konsistente normative Grundlage für Risikoentscheidungen zu schaffen und nachgelagerte Akteure zu befähigen. Dazu können der Geltungsbereich mit risikobezogener Einordnung zum Geschäfts- und Aufgabenbezug sowie Kriterien für die Zuweisung eines qualifizierten Risiko-Eigentümers festgelegt werden; die Richtlinie kann Risikoszenarien mit Bedrohungen und Ursachen als methodischen Rahmen vorgeben. Bewertungsmethoden für Eintrittswahrscheinlichkeit und Auswirkung einschließlich Risikomatrix sowie Vorgaben zu Erkennungsmaßnahmen mit Erfolgsraten sind zweckmäßig. Ergänzend dazu können Kriterien für die Autorisierung und Akzeptanz von Restrisiken, Schlussfolgerungen zu Minderungsmechanismen und deren Einfluss auf Risikoniveaus sowie Vorgaben zur Kommunikation adressiert werden; eine mindestens jährliche Überprüfung der Richtlinie ist empfehlenswert.

**Betreiber:** Ziel ist es, dass eine organisationsspezifische Richtlinie den Rahmen für das betriebliche Risikomanagement im Einsatzkontext verbindlich vorgibt. Dazu können die vom Anbieter bereitgestellten Risikoinformationen als Grundlage herangezogen und um einsatzspezifische Geltungsbereiche, Szenarien und Bedrohungen ergänzt werden; Kriterien für die Benennung eines qualifizierten Risiko-Eigentümers können festgelegt werden. Bewertungsmethoden und Risikomatrix können auf den Betriebskontext angepasst, Vorgaben für Erkennungsmaßnahmen und Akzeptanzkriterien für Restrisiken definiert werden. Ergänzend dazu können Kommunikationswege, Berichtspflichten an das Management sowie eine regelmäßige Überprüfung der Richtlinie bei veränderten Einsatzbedingungen vorgesehen werden.

<!-- p. 16 -->

#### GCS.2.2 Entwicklungsrichtlinien dokumentieren

**Kriterium:** Verantwortungsträger soll Richtlinie und Anweisungen für den Entwicklungsprozess des KI-Systems bestehend aus mindestens Anforderungen an Trainingsmaterial (Datensätze, für das Training benötigte Leitfäden), Systemrobustness, Entwurf, Entwicklung, Auslieferung, Verifikation (z. B. Anwendungstests, Code-Reviews), Validierung, relevanten Teilsystemen sowie Prüf- und Freigabeverfahren durch das Management dokumentieren.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass die Vorgaben für die Entwicklung des Systems transparent festgehalten sind und so zum einen im Nachgang nachvollziehbar sind, als auch zukünftig konsistent als Grundlage für weitere Entwicklungen genutzt werden können. Dazu kann der Dokumentationsumfang Anforderungen an Trainingsmaterial, z. B. Datensätze und Leitfäden, Aspekte der Systemrobustness sowie Phasen wie Entwurf, Entwicklung und Auslieferung enthalten. Darunter fallen auch Anweisungen zu Prüfaktivitäten wie Verifikation, z. B. Anwendungstests und Code-Reviews, und Validierung sowie die Berücksichtigung relevanter Teilsysteme. Ergänzend können Review- und Freigabeverfahren durch das Management definiert werden, etwa als Sign-off vor wesentlichen Entwicklungsschritten oder vor der Auslieferung. Klare Zuständigkeiten, Versionierung und Änderungsverfolgung unterstützen den Sinn und Zweck der Dokumentation.

<!-- p. 17 -->

#### GCS.2.3 Prozess für KI-Policy verankern

**Kriterium:** Verantwortungsträger soll Prozess für KI-Policy für den internen Gebrauch unter Beachtung regulatorischer Vorgaben, bestehend aus einer dokumentierten Strategie für die Entwicklung und den Einsatz von KI inklusive KI-Zielen und Vorgaben zu deren Erreichung, einer Aufbau- und Ablauforganisation für Entwicklung und Betrieb von KI-Systemen, einem Rollen- und Rechtekonzept, einem vertraulichen internen Melde- und Eskalationsverfahren für KI-bezogene Risiken, Bedenken und mögliche Regelverstöße mit Schutz gutgläubig meldender Mitarbeitender vor Benachteiligung, Richtlinien zur zulässigen Nutzung von KI-Technologien in der Organisation für sämtliches Personal sowie einem Reviewzyklus zur regelmäßigen Überprüfung der Policy auf Aktualität, Angemessenheit und Wirksamkeit verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, einen verbindlichen internen Rahmen für Entwicklung, Bereitstellung und Nutzung von KI zu schaffen und dessen Wirksamkeit aktuell zu halten. Dazu können eine klare Zielsetzung samt Geltungsbereich, Aufbau- und Ablauforganisation sowie Rollen und Verantwortlichkeiten dokumentiert werden. Zur Operationalisierung der Aufbau- und Ablauforganisation können zentrale Tätigkeiten im KI-Lebenszyklus, z. B. Entwicklung, Test und Freigabe, Bereitstellung und Überwachung, mit Zuständigkeiten, Schnittstellen und Entscheidungsbefugnissen hinterlegt werden, beispielsweise in einer RACI-Matrix oder in Prozessmodellen. Ein Rollen- und Rechtekonzept kann Zuständigkeiten für Entwicklung und Bereitstellung regeln. Richtlinien zur zulässigen Nutzung von KI-Technologien können für sämtliches Personal formuliert werden. Die Verantwortung für Pflege, Weiterentwicklung und Überwachung der Umsetzung der KI-Policy könnte einzelnen Personen, bestehenden Funktionen oder Gremien zugeordnet werden. Auch eine verteilte Wahrnehmung mit klar geregelten Zuständigkeiten und Schnittstellen wäre möglich und kann in dieselbe Darstellung aufgenommen werden. Review-Kriterien können Eignung, Angemessenheit und Wirksamkeit abdecken. Auslöser sind z. B. neue Technologien, regulatorische Änderungen oder Vorfälle. Ergänzend dazu können Änderungen versioniert dokumentiert, kommuniziert und in angrenzende Managementsysteme eingebunden werden, z. B. für Qualität und Informationssicherheit. Das interne Melde- und Eskalationsverfahren kann auf bestehenden Melde- oder Hinweisgebersystemen aufbauen. Leicht zugängliche Meldewege für sämtliches Personal, insbesondere Mitarbeitende in Entwicklung und Betrieb, sowie klare Zuständigkeiten für Bewertung, Bearbeitung und risikogerechte Eskalation unterstützen dessen Wirksamkeit.

**Betreiber:** Ziel ist es, dass der Einsatz von KI im eigenen Kontext steuerbar und regelkonform ausgestaltet wird. Dazu kann eine KI-Richtlinie an den Einsatzkontext angepasst und mit internen Vorgaben abgestimmt werden, z. B. Informationssicherheit. Zur Operationalisierung der Aufbau- und Ablauforganisation können zentrale Tätigkeiten im Einsatz von KI-Systemen, z. B. Inbetriebnahme, menschliche Aufsicht, Überwachung und Vorfallbehandlung, mit Zuständigkeiten, Schnittstellen und Entscheidungsbefugnissen hinterlegt werden, beispielsweise in einer RACI-Matrix oder in Prozessmodellen. Ein Rollen- und Rechtekonzept kann Zuständigkeiten für Betrieb, Überwachung und Nutzung regeln. Richtlinien zur zulässigen Nutzung können für sämtliches Personal formuliert und in betriebliche Verfahren wie Schulung, Vorfallbehandlung und Änderungsmanagement eingebunden werden. Die Verantwortung für Pflege, Weiterentwicklung und Überwachung der Umsetzung der KI-Policy könnte einzelnen Personen, bestehenden Funktionen oder Gremien zugeordnet werden. Auch eine verteilte Wahrnehmung mit klar geregelten Zuständigkeiten und Schnittstellen wäre möglich und kann in dieselbe Darstellung aufgenommen werden. Periodische Reviews können Praxiserfahrungen, neue Risiken und geänderte Vorgaben berücksichtigen. Ergänzend dazu können Abweichungen dokumentiert und Begrenzungsmaßnahmen festgelegt werden. Eine Kommunikation an betroffene Rollen ist empfehlenswert. Das interne Melde- und Eskalationsverfahren kann auf bestehenden Melde- oder Hinweisgebersystemen aufbauen. Leicht zugängliche Meldewege für sämtliches Personal sowie klare Zuständigkeiten für Bewertung, Bearbeitung und risikogerechte Eskalation unterstützen dessen Wirksamkeit.

<!-- p. 18 -->

<!-- p. 19 -->

#### GCS.2.4 KI-Regelungen in AGB/EULA dokumentieren

**Kriterium:** Verantwortungsträger soll KI-spezifische Regelungen zu Nutzerrechten, -pflichten und -haftung in den allgemeinen Geschäftsbedingungen und Endnutzer-Lizenzvereinbarungen oder bei ausschließlich interner Nutzung in gleichwertigen internen Nutzungsregelungen dokumentieren.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Zweck der Anforderung ist es, Rechtssicherheit zu schaffen und Erwartungen zwischen Anbieter und Nutzenden für KI-Funktionen klar zu adressieren. Dazu ist inhaltlich eine konsistente Abdeckung von Nutzereingaben, z. B. Prompts, Rechten und Eigentum an Ausgaben, Haftung, Compliance-Anforderungen sowie Grenzen der Nutzung der Ausgaben zweckmäßig. Der Schutz sensibler Daten ist hervorzuheben; dies umfasst auch Transparenz zu Datenverarbeitung und -speicherung. Ergänzend dazu ist sprachliche Klarheit erstrebenswert; eine interne Qualitätssicherung und Prüfung auf regulatorische Anforderungen ist empfehlenswert. Bei ausschließlich interner Nutzung können gleichwertige interne Nutzungsregelungen, beispielsweise Dienstvereinbarungen oder Nutzungsrichtlinien, an die Stelle von allgemeinen Geschäftsbedingungen und Endnutzer-Lizenzvereinbarungen treten, sofern sie die genannten Inhalte entsprechend abdecken; für externe Nutzende bleiben Regelungen in allgemeinen Geschäftsbedingungen und Endnutzer-Lizenzvereinbarungen erforderlich.

<!-- p. 20 -->

### GCS.3 Metriken & Messkonzept definieren

#### GCS.3.1 Qualitätsmanagementprozess verankern

**Kriterium:** Verantwortungsträger soll Qualitätsmanagementprozess bestehend aus der Bewertung des Bedarfs in der jeweiligen Qualitätsdimension, der Festlegung von Anforderungen, der Festlegung von Metriken inklusive Thresholds sowie Tests zur Bewertung der Anforderungserfüllung, der Verankerung eines Testplans unter repräsentativen Bedingungen des Anwendungsbereichs, der Ausführung der Tests, der Dokumentation der Ergebnisse einschließlich Abweichungen und KPIs, dem Ergreifen bedarfsgerechter Maßnahmen zur Anpassung, sowie der Überprüfung der Wirksamkeit der ergriffenen Maßnahmen verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass ein systematischer Qualitätsmanagementprozess über alle relevanten Qualitätsdimensionen hinweg etabliert wird, um die Güte des KI-Systems nachvollziehbar zu belegen und bei Änderungen sicher adressieren zu können. Dazu kann die Bewertung des Bedarfs in der jeweiligen Qualitätsdimension gehören; Anforderungen können risikobasiert festgelegt und mit geeigneten Metriken und Tests hinterlegt werden. Ein Testplan unter repräsentativen Bedingungen des Anwendungsbereichs kann verankert und ausgeführt werden; Ergebnisse einschließlich Abweichungen und KPIs können dokumentiert werden. Ergänzend dazu kann die Wirksamkeit ergriffener Maßnahmen überprüft und bei Bedarf nachgesteuert werden; die Dokumentation kann Nachvollziehbarkeit für nachgelagerte Akteure sicherstellen. Metriken und Schwellenwerte können je nach Einsatzkontext periodisch, fensterbasiert oder synchron an einzelnen Verarbeitungspunkten erhoben und gegebenenfalls in Echtzeit ausgewertet werden. Metriken können auch qualitativer Natur sein, etwa bei der Bewertung sprachlicher oder offener Ausgaben, und Schwellenwerte entsprechend als begründete Akzeptanzkriterien formuliert werden, sofern die Bewertungslogik vorab festgelegt, dokumentiert und konsistent angewendet wird.

**Betreiber:** Ziel ist es, dass die Qualität des KI-Systems im Einsatzkontext systematisch überwacht und aufrechterhalten wird. Dazu können die vom Anbieter dokumentierten Anforderungen, Metriken und Tests auf den konkreten Einsatzkontext übertragen und bei Bedarf ergänzt werden; ein betrieblicher Testplan kann unter repräsentativen Einsatzbedingungen verankert und regelmäßig ausgeführt werden. Ergebnisse einschließlich Abweichungen und KPIs können dokumentiert und bewertet werden. Ergänzend dazu kann die Wirksamkeit betrieblicher Maßnahmen überprüft, bei Kontextänderungen nachgesteuert und relevante Erkenntnisse an den Anbieter zurückgemeldet werden. Metriken und Schwellenwerte können je nach Einsatzkontext periodisch, fensterbasiert oder synchron an einzelnen Verarbeitungspunkten erhoben und gegebenenfalls in Echtzeit ausgewertet werden. Metriken können auch qualitativer Natur sein, etwa bei der Bewertung sprachlicher oder offener Ausgaben, und Schwellenwerte entsprechend als begründete Akzeptanzkriterien formuliert werden, sofern die Bewertungslogik vorab festgelegt, dokumentiert und konsistent angewendet wird.

<!-- p. 21 -->

#### GCS.3.2 Qualitätsmanagementprozess für Transparenz

**Kriterium:** Verantwortungsträger soll Qualitätsmanagementprozess für Transparenz verankern **. Abhängigkeit:** GCS.3.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, den erforderlichen Grad an Transparenz fundiert festzulegen und nachvollziehbar zu dokumentieren, sodass Nutzende und betroffene Personen über Einsatz, Fähigkeiten und Grenzen des KI-Systems angemessen informiert werden. Dazu kann festgelegt werden, welche Informationen offengelegt werden – z. B. die Tatsache, dass es sich um ein KI-System handelt, der Verwendungszweck, die Systemfähigkeiten und -grenzen sowie der Umgang mit den Ausgaben. Rechtliche Transparenz- und Kennzeichnungspflichten können eingeordnet und Ergebnisse der Risikoanalyse einbezogen werden; Adressatengruppen und das jeweils angemessene Informationsniveau können bestimmt werden. Ergänzend dazu können Form, Zeitpunkt und Kanal der Transparenzinformationen sowie die Einbindung von Fachexperten und die Dokumentation der Festlegungen beschrieben werden.

**Betreiber:** Ziel ist es, dass die vom Anbieter bereitgestellten Transparenzinformationen im Einsatzkontext wirksam an Nutzende und betroffene Personen vermittelt werden. Dazu können Kennzeichnungs- und Informationspflichten im konkreten Anwendungsfall umgesetzt und in Benutzerführung, Schulungen und Kommunikationswege überführt werden; einsatzspezifische Transparenzbedarfe können ergänzt werden. Ergänzend dazu ist die Abbildung auf eigene regulatorische Pflichten zweckmäßig; die Bereitstellung der Informationen kann nachvollziehbar dokumentiert werden.

<!-- p. 22 -->

#### GCS.3.3 Qualitätsmanagementprozess für Robustness

**Kriterium:** Verantwortungsträger soll Qualitätsmanagementprozess für Robustness verankern.

**Abhängigkeit:** GCS.3.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass die Robustness des KI-Systems fundiert und einsatzbezogen nachgewiesen werden kann, sodass Performancegrenzen, Unsicherheiten und Fehlfunktionen frühzeitig erkannt und adressiert werden können. Dazu kann eine an Anwendungsbereich und Nutzen ausgerichtete Auswahl unterschiedlicher Metrik- und Testkategorien gehören; risikobasiert können standardisierte, wiederholbare Tests durchgeführt werden, beispielsweise Sensitivitätsanalysen, Feature-Perturbationen, Tests bei Datenund Konzeptdrift, Edge-Cases sowie Modalitätsausfällen bei multimodalen Systemen, ergänzt um Unsicherheitsquantifizierung; die Auswahl ist nicht abschließend und richtet sich nach Modelltyp und Einsatzkontext. Dabei können auch synthetische Daten zur Erprobung unter repräsentativen Extrembedingungen eingesetzt werden. Methoden zur Unsicherheitsbestimmung einschließlich Kalibrierungsmetriken können je nach Modelltyp eingesetzt oder durch probabilistische Architekturen unterstützt werden; Mechanismen zur Detektion fehlerhafter Eingaben können vorgesehen werden. Methoden können pro Modell und, bei aggregiertem Output, zusätzlich auf Systemebene definiert werden. Ergänzend dazu können Schwellenwerte einsatzszenario-gestuft festgelegt und anhand Zweck, Modelltyp und Systemzuschnitt begründet dokumentiert werden.

**Betreiber:** Ziel ist es, dass die Robustness des KI-Systems im Einsatzkontext kontinuierlich überwacht und aufrechterhalten wird. Dazu können die vom Anbieter definierten Robustnessmetriken und Schwellenwerte operativ angewendet und überwacht werden; relevante Szenarien können risikobasiert für den eigenen Einsatzkontext ausgewählt und um weitere betriebliche Edge-Cases und Extrembedingungen ergänzt werden. Mechanismen zur Detektion fehlerhafter Eingaben können aktiviert und überwacht werden; Abweichungen von definierten Toleranzintervallen können dokumentiert und eskaliert werden. Ergänzend dazu können Erkenntnisse zu Robustnesseinbußen, neuen Edge-Cases oder veränderten Einsatzbedingungen regelmäßig ausgewertet und an den Anbieter zurückgemeldet werden; eine Anpassung betrieblicher Schwellenwerte kann in Abstimmung mit dem Anbieter erfolgen. Ergänzend können direktionale, an einzelnen Übergangspunkten erhobene Laufzeitindikatoren als frühzeitige Auslöser für Eskalations- oder Rückfallmaßnahmen berücksichtigt werden.

<!-- p. 23 -->

#### GCS.3.4 Qualitätsmanagementprozess für Performance

**Kriterium:** Verantwortungsträger soll Qualitätsmanagementprozess für Performance verankern **. Abhängigkeit:** GCS.3.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass ein belastbarer, kontextbezogener Testplan für Performancefähigkeit etabliert wird, sodass die Systemgüte nachvollziehbar belegt und bei Änderungen sicher adressiert werden kann. Dazu kann die Festlegung von Testobjekten gehören; Testmethoden, die vorgesehene Metriken abdecken, können definiert werden, bei Bedarf durch fortgeschrittene Verfahren ergänzt und in ihren Eigenschaften dokumentiert werden. Testdaten und -parameter können beschrieben sowie eine produktionsnahe Testumgebung und Testfrequenzen festgelegt werden; dies umfasst auch Pläne für die Betriebsphase. Ressourcenerfordernisse und Zuständigkeiten können benannt werden. Der Plan kann am Anwendungskontext ausgerichtet und die Abdeckung relevanter Szenarien begründet werden.

**Betreiber:** Ziel ist es, dass der Testplan im Betrieb wirksam umgesetzt wird, damit Performancefähigkeit unter realitätsnahen Bedingungen abgesichert bleibt. Dazu kann die Planung und Durchführung regelmäßiger Tests gehören, mit besonderem Fokus nach Systemanpassungen oder veränderten Betriebsdaten. Produktionsnahe Testumgebungen können genutzt werden; definierte Metriken und Methoden können operativ angewendet und Ergebnisse dokumentiert werden. Ausreichende Ressourcen und eine verantwortliche Person können benannt werden. Ergänzend dazu können Testdatenquellen und - parameter beschrieben und aktuell gehalten werden; die Abdeckung relevanter Betriebsszenarien kann fortlaufend überprüft und der Testplan bei Kontextänderungen aktualisiert werden.

<!-- p. 24 -->

#### GCS.3.5 Qualitätsmanagementprozess für Bias

**Kriterium:** Verantwortungsträger soll Qualitätsmanagementprozess für die Vermeidung von ungerechtfertigtem Bias verankern.

**Abhängigkeit:** GCS.3.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, risikobasierte und auf den Einsatzzweck abgestimmte Messgrößen für Bias festzulegen und nachvollziehbar zu begründen. Dazu kann die Auswahl die Risikobewertung heranziehen und die passende Bias-Definition bestimmen, Kombinationen sind oft zweckmäßig. Toleranzintervalle können risikoorientiert kalibriert und begründet werden. Ergänzend dazu können Auswahl, Intervalle und Gründe dokumentiert werden; Konsistenz ist erstrebenswert, Annahmen und Zielkonflikte können transparent erläutert werden. Weiterführende Informationen zu Bias in dem Kontext des Kataloges können Veröffentlichungen des BSI, bspw. Bias in der künstlichen Intelligenz, entnommen werden.

**Betreiber:** Ziel ist es, dass die vom Anbieter festgelegten Bias-Messgrößen im Einsatzkontext angewendet und auf Angemessenheit geprüft werden. Dazu können die definierten Metriken und Toleranzintervalle operativ überwacht und Ergebnisse gegen die dokumentierten Schwellwerte geprüft werden; kontextspezifische Biasrisiken können zusätzlich identifiziert und bewertet werden. Ergänzend dazu können Abweichungen dokumentiert und bei systematischen Auffälligkeiten Gegenmaßnahmen eingeleitet oder an den Anbieter eskaliert werden; Erkenntnisse zur Angemessenheit der gewählten Bias-Definitionen im konkreten Einsatz können zurückgemeldet werden. Weiterführende Informationen zu Bias in dem Kontext des Kataloges können Veröffentlichungen des BSI, bspw. Bias in der künstlichen Intelligenz, entnommen werden.

<!-- p. 25 -->

#### GCS.3.6 Qualitätsmanagementprozess für Erklärbarkeit

**Kriterium:** Verantwortungsträger soll Qualitätsmanagementprozess für Erklärbarkeit verankern.

**Abhängigkeit:** GCS.3.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, den Bedarf an Erklärbarkeit des Systems zu bewerten und zu dokumentieren, sodass verschiedene Stakeholder anhand bereitgestellter Erklärungen Modellentscheidungen und -verhalten nachvollziehen können. Dazu kann die Bewertung Systemzweck und betroffene Stakeholder einbeziehen; potenzielle Schäden, Nutzerbedarfe für menschliche Entscheidungen und den Umgang mit Ausreißern berücksichtigen; rechtliche und regulatorische Pflichten einordnen; die Abwägung zwischen Erklärbarkeit und Performancefähigkeit transparent machen sowie begründetes Nutzerinteresse würdigen. Ergänzend dazu können Kriterien, Zielniveau, Methodenwahl (z. B. nachträgliche Erklärungen (global/lokal)), Grenzen sowie Berichts- und Kommunikationsansatz dokumentiert werden. Ergänzend dazu können die Aussagekraft der eingesetzten Erklärverfahren anwendungsfallspezifisch bewertet und die Ergebnisse einschließlich bestehender Unsicherheiten und Grenzen dokumentiert und verständlich kommuniziert werden.

**Betreiber:** Ziel ist es, dass die im Einsatzkontext erforderliche Erklärbarkeit zweckmäßig bestimmt und für Betroffene nutzbar bereitsteht. Dazu kann die Anbieterbewertung übernommen und für den konkreten Anwendungsfall präzisiert werden; Informationsbedarfe der Nutzenden und Voraussetzungen menschlicher Entscheidungen können adressiert werden. Verfahren zum Umgang mit Ausreißern sowie Melde- und Auskunftspflichten gegenüber Interessierten und Aufsichtsstellen können eingeplant werden. Ergänzend dazu können Entscheidung und Grad der Erklärbarkeit, bereitgestellte Nutzerinformationen sowie die zugrunde liegenden Annahmen und Grenzen der Erklärungsmethoden dokumentiert werden. Zusätzlich kann die Aussagekraft der bereitgestellten Erklärungen im konkreten Einsatzkontext bewertet und eine verständliche Kommunikation bestehender Unsicherheiten und Grenzen gegenüber Nutzenden vorgesehen werden.

<!-- p. 26 -->

### GCS.4 Security Governance: Schutzziele & Threat Modelling, Red Teaming

#### GCS.4.1 Maßnahmen und Sicherheitskontrollen für Zugang zu KI-Daten

**Kriterium:** Verantwortungsträger soll Maßnahmen und Sicherheitskontrollen für den Zugang zu relevanten Datensätzen über den gesamten KI-Lebenszyklus verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter**: Ziel ist es, dass der Anbieter den Zugang zu KI-Daten über den gesamten Lebenszyklus risikoorientiert absichert, sodass sensible, personenbezogene und proprietäre Informationen geschützt und nachgelagerte Akteure auf klar definierte Kontrollen aufbauen können. Dazu kann die Festlegung individueller, zweckgebundener Zugriffsrechte gehören; Least-Privilege und Need-to-know sind vorzusehen, Aufgaben sind zu trennen. Dies umfasst auch regelmäßige Rezertifizierungen und den Entzug von Rechten bei Rollen- oder Beschäftigungswechseln; unbefugter Zugriff ist technisch-organisatorisch zu verhindern. Ein technisches Zugriffsmanagementsystem kann betrieben und in der Datendokumentation beschrieben werden. Ergänzend dazu sind Datenübertragungen zwischen Parteien beispielsweise in die Cloud mit Verschlüsselung und Kommunikationssicherheit abzusichern und zu dokumentieren; bei personenbezogenen Daten ist z. B. Betroffenenzugang zu berücksichtigen. Abhängig vom Schutzbedarf können geeignete kryptografische Maßnahmen die Integrität, Authentizität und Herkunft von KI-Daten sowie die Vertrauenswürdigkeit von Datenquellen über Systemgrenzen hinweg sicherstellen.

<!-- p. 27 -->

#### GCS.4.2 Abgestufte Sicherheitskontrollen

**Kriterium:** Verantwortungsträger soll Mechanismen zur Umsetzung abgestufter Sicherheitsmaßnahmen für das KI-System nach Risiko, Sensitivität und Kritikalität von System und Daten verankern **. Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass für das gesamte KI-System risikobasierte Sicherheitsstufen festgelegt und dazu passende, mehrschichtige Sicherheitsmaßnahmen ausgewählt werden. Dazu können Mechanismen so gestaltet werden, dass Kontrollen in Stufen nach Risiko, Sensitivität oder Kritikalität von System und Daten anwendbar sind. Bereits umgesetzte Zugangskontrollen zur Absicherung des Datenzugangs können Bestandteil dieser Abstufung sein, sofern sie den Anforderungen der jeweiligen Sicherheitsstufe entsprechen; eine doppelte Umsetzung ist nicht erforderlich. Soweit der Anbieter die Hosting-Infrastruktur betreibt, können hierzu insbesondere Netzwerk- und Zugangskontrollen wie sichere Gateways, VPN und gesteuertes Routing für KI-/ML-Systeme zählen. Bei besonders hohem Schutzbedarf kann als weitreichende Schutzmaßnahme auch eine physische Trennung von Systemen oder Netzen vorgesehen werden; einschlägige Geheimschutzvorgaben, etwa bei der Verarbeitung von VS-NfD, können dabei besondere Anforderungen an die Architektur begründen. Unabhängig vom Betriebsmodell können abgestufte Kontrollen auf Anwendungs- und Inferenzebene vorgesehen werden, z. B. für die Strenge der Eingabevalidierung und Ausgabefilterung, Umfang und Aufbewahrungsdauer der Protokollierung von Einund Ausgaben, Anfrage- und Token-Limits, den zulässigen Zugriff auf Werkzeuge, Datenquellen und externe Aktionen sowie Schwellenwerte, ab denen Ausgaben oder Aktionen vor ihrer Wirksamkeit einer menschlichen Bestätigung bedürfen. Kriterienkataloge und Zuordnungsregeln, z. B. Datenklassifizierung und Systemkritikalität, können die Stufenbildung stützen; richtlinien- und vorlagenbasierte Konfigurationen sind zweckmäßig, und Automatisierung über Zugangsmanagement mit rollen- oder attributbasiertem Rechtekonzept kann unterstützen. Ergänzend dazu können die Ausprägungen je Stufe, die Schutzschichten sowie die Auslösebedingungen nachvollziehbar dokumentiert und versioniert werden. Gesteuertes Routing kann Übertragungen anhand von Datenklassifikation, Verarbeitungszweck, Nutzerrolle und zulässigem Ziel differenziert zulassen, unterbinden, anonymisieren bzw. redigieren oder auf einen zulässigen Verarbeitungsweg leiten.

**Betreiber:** Ziel ist es, dass im Betrieb jeweils die angemessene Sicherheitsstufe risikobasiert ausgewählt wird und die zugehörigen Sicherheitsmaßnahmen und Schutzschichten wirksam sind. Dazu können bereitgestellte Stufen übernommen und anhand eigener Risiko-, Sensitivitäts- und Kritikalitätsbewertungen ausgewählt werden. Netzwerkkontrollen wie Gateways, VPN und Routing können berücksichtigt werden, soweit sie im Verantwortungs- und Einflussbereich des Betreibers liegen. Ergänzend können abgestufte Kontrollen auf Anwendungs- und Inferenzebene konfiguriert werden, z. B. für die Strenge der Eingabevalidierung und Ausgabefilterung, Umfang und Aufbewahrungsdauer der Protokollierung von Ein- und Ausgaben, Anfrage- und Token-Limits, den zulässigen Zugriff auf Werkzeuge, Datenquellen und externe Aktionen sowie Schwellenwerte, ab denen Ausgaben oder Aktionen vor ihrer Wirksamkeit einer menschlichen Bestätigung bedürfen. Überwachung auf die Einhaltung der gewählten Stufe ist empfehlenswert; Abweichungen können analysiert und korrigiert werden. Ergänzend dazu kann die Zuordnung von Systemen und Daten zu den Stufen regelmäßig überprüft und bei Bedarf angepasst werden. Übertragungen können anhand von Datenklassifikation, Verarbeitungszweck, Nutzerrolle und zulässigem Ziel differenziert zugelassen, unterbunden, anonymisiert bzw. redigiert oder auf einen zulässigen Verarbeitungsweg geleitet werden.

<!-- p. 28 -->

#### GCS.4.3 Architektur- und Designentscheidungen nach Security-by-Design

**Kriterium:** Verantwortungsträger soll sicherheitsbewusste Architektur- und Designentscheidungen für das KI-System nach Security-by-Design, einschließlich Daten und KI-Komponenten verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Zweck der Anforderung ist es, Vertraulichkeit, Integrität und Verfügbarkeit durch robuste Architekturentscheidungen zu stärken und erkannte Bedrohungen adressierbar zu machen. Dazu kann die Auswahl von Modellfamilie und -architektur Sicherheitsmerkmale wie Robustness, Angriffsfläche und Interpretierbarkeit berücksichtigen; sicherheitsrelevante Zielkonflikte können nachvollziehbar dokumentiert werden. Ergänzend dazu sind KI-spezifische Sicherheitskontrollen (z. B. Eingabevalidierung, Ausgabebereinigung, Schutzgrenzen, Zugriffsbeschränkungen) sinnvoll; Sicherheits- und Vertrauensgrenzen zwischen KI- und konventionellen Komponenten können definiert werden. Darüber hinaus können Metriken und Schwellenwerte auf Verwundbarkeiten analysiert und gegen die Bedrohungsanalyse begründet werden. Ergänzend können abhängig vom Schutzbedarf kryptografische Sicherheitskontrollen zur Absicherung der Integrität und Authentizität von Modellartefakten, Datenlieferketten, Komponentenidentitäten und Kommunikationsbeziehungen vorgesehen werden. Bei der Ableitung und Auswahl KI-spezifischer Sicherheitsanforderungen und -kontrollen können einschlägige Leitlinien, z. B. der OWASP, unter Berücksichtigung des jeweiligen KI-Systemtyps und der identifizierten Bedrohungen herangezogen werden.

<!-- p. 29 -->

#### GCS.4.4 Risikomanagementprozess für KI-spezifisches Schwachstellenmanagement

**Kriterium:** Verantwortungsträger soll Risikomanagementprozess für KI-spezifisches Schwachstellenmanagement inkl. entsprechender Sicherheitsziele, einem Geltungsbereich mit schützenswerten KI-spezifischen Assets (Modelle, Daten, Pipelines, Schnittstellen) sowie zugeordneten Sicherheitsanforderungen und Reaktionsfristen je Schweregrad verankern.

**Abhängigkeit:** GCS.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Schwachstellen in KI-gestützten Anwendungen – sowohl klassische Software-Schwachstellen als auch KI-spezifische Schwachstellen in Modellen, Trainings- und Eingabedaten, Prompts, Bibliotheken und der ML-Lieferkette – über den gesamten Lebenszyklus strukturiert identifiziert, priorisiert, behoben und verifiziert werden, sodass Risiken zeitnah und nachvollziehbar reduziert werden. Dazu kann eine Governance mit klaren Rollen, Eskalationswegen und funktionsübergreifender Koordination gehören; konsistente Dokumentationsstandards können Nachvollziehbarkeit und Auditierbarkeit erhöhen. Risikobasierte Priorisierung unter Berücksichtigung der Exploitierbarkeit und Reaktionsfristen je Schweregrad könnten zweckmäßig sein; die Orientierung an geeigneten Bewertungsmethoden wie CVSS oder OWASP AIVSS könnte eine konsistente Einstufung unterstützen. Eine Priorisierung nach CVSS und Ausnutzbarkeit eignet sich insbesondere für Schwachstellen in Softwarekomponenten. Für KI-spezifische Schwachstellen, die keinem versionierten Softwarefehler entsprechen, kann ergänzend ein Schweregradmodell definiert und dokumentiert werden, das insbesondere die Auswirkungen einer erfolgreichen Ausnutzung auf die Schutzziele des KI-Systems sowie den zur Reproduktion erforderlichen Aufwand berücksichtigt. Die Einordnung kann sich an einer etablierten, öffentlich dokumentierten Taxonomie KI-spezifischer Angriffstechniken unter Angabe der verwendeten Version orientieren. Für die festgelegten Schweregrade können entsprechende Reaktionsfristen definiert werden. Automatisierung in CI/CD kann Scans, Tracking und, wo sinnvoll, Remediation beschleunigen. Ergänzend dazu können Qualitätssicherungsmaßnahmen wie Retests und Root-Cause-Analysen erfolgen; Findings aus Monitoring und angriffsbasierter Bewertung können als Eingang dienen, und die Remediation kann über das Change-Management umgesetzt werden.

**Betreiber:** Ziel ist es, dass bekannt gewordene Schwachstellen im Einsatzkontext strukturiert identifiziert, priorisiert, behoben und verifiziert werden, sodass Risiken zeitnah und nachvollziehbar reduziert werden. Dazu kann ein Prozess gehören, der Sicherheitshinweise des Anbieters entgegennimmt, die Auswirkung auf die eigene Nutzung bewertet und Maßnahmen wie Updates, Konfigurationsänderungen oder temporäre Nutzungsbeschränkungen koordiniert. Klare Rollen, Eskalationswege und Reaktionsfristen je Schweregrad sind zweckmäßig; risikobasierte Priorisierung, z. B. nach Ausnutzbarkeit und betroffenen Geschäftsprozessen, kann die Steuerung unterstützen. Soweit KI-spezifische Schwachstellen nicht angemessen anhand von CVSS bewertet werden können, kann ergänzend ein dokumentiertes Schweregradmodell angewendet werden, das insbesondere die Auswirkungen auf die Schutzziele des im Einsatzkontext betriebenen KI-Systems sowie den zur Reproduktion erforderlichen Aufwand berücksichtigt. Dabei können die Bewertungsvorgaben des Anbieters und eine etablierte, öffentlich dokumentierte Taxonomie KI-spezifischer Angriffstechniken unter Angabe der verwendeten Version herangezogen werden. Für die festgelegten Schweregrade können entsprechende Reaktionsfristen definiert werden. Ergänzend dazu sind die Rückmeldung eigener Beobachtungen an den Anbieter, z. B. verdächtige Ausgaben oder Auffälligkeiten bei Integrationen, sowie Schwachstellenprozesse für eigene angrenzende Komponenten empfehlenswert; die Umsetzung von Korrekturen kann über das Change-Management gesteuert werden.

<!-- p. 30 -->

### GCS.5 Human Oversight (HO), Human in the Loop (HITL) & Kompetenz

#### GCS.5.1 Prozess zum Schutz menschlicher Integrität verankern

**Kriterium:** Verantwortungsträger soll Prozess zum Schutz menschlicher Integrität zur Wahrung der menschlichen Autonomie und Vermeidung emotionaler Abhängigkeit und verdeckter oder ausbeuterischer Manipulation von Überzeugungen, Emotionen oder Verhalten der Nutzenden durch das KI-Produkt und zur Minimierung schädlicher Beeinflussung verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass das KI-Produkt keine verdeckte oder ausbeuterische Einflussnahme bewirkt und die menschliche Autonomie der Nutzenden geschützt wird. Dazu können Maßnahmen die Analyse von Systemmerkmalen und Interaktionsmustern umfassen, z. B. manipulative Gestaltungsmuster, persuasive oder unterschwellige Techniken, kognitiven Bias und emotional aufgeladene Sprache. Funktionen zur Inhaltserzeugung, Personalisierung und Empfehlung können auf Einflusspotenziale geprüft und Reaktionen auf emotional belastete Nutzende berücksichtigt werden. Der Prozess kann die zu bewertenden Kategorien der Einflussnahme, die jeweils anzuwendende Methodik und Akzeptanzkriterien sowie regelmäßige und anlassbezogene Bewertungsintervalle festlegen. Zu den Kategorien können insbesondere manipulative Gestaltungsmuster, persuasive oder unterschwellige Techniken, emotional ausbeuterische Sprache sowie Personalisierungs- oder Empfehlungsmechanismen gehören, die eine fortgesetzte Nutzung verstärken. Darüber hinaus können beobachtbare Indikatoren für den Betrieb definiert und den Betreibern bereitgestellt werden. Bewertungsergebnisse einschließlich festgestellter Abweichungen und daraus abgeleiteter Maßnahmen können nachvollziehbar dokumentiert werden. Ergänzend dazu sind Schutzmaßnahmen empfehlenswert, einschließlich Kontrollen gegen emotional ausbeuterische Muster; Restrisiken können bewertet und dokumentiert werden. Darüber hinaus kann die Überwachung entstehende Muster und Abhängigkeitsdynamiken kennzeichnen; Korrekturen können begründet und nachgehalten werden.

**Betreiber:** Ziel ist es, dass im Einsatzkontext Manipulationsrisiken reduziert und erkannte Muster wirksam adressiert werden können. Dazu können Schutzmechanismen im Betrieb aktiviert, konfiguriert und regelmäßig getestet werden; auffällige Ausgaben, emotional ausbeuterische Sprache oder anomale Interaktionen können überwacht und eskaliert werden. Korrekturmaßnahmen (z. B. Anpassung von Prompts, Filtern, Personalisierungsgrenzen) können zeitnah erfolgen und nachvollziehbar dokumentiert werden; besondere Aufmerksamkeit kann Interaktionen mit Nutzenden in Belastungssituationen gelten. Ergänzend dazu sind Rückmeldungs- und Meldekanäle zweckmäßig. Darüber hinaus können Ergebnisse aus Überwachung und Nutzerrückmeldungen in Betriebsentscheidungen und Rückmeldungen an den Anbieter einfließen. Hierfür können die vom Anbieter festgelegten Bewertungskategorien, Methoden, Akzeptanzkriterien und Indikatoren auf den konkreten Einsatzkontext angepasst und um einsatzspezifische Aspekte ergänzt werden. Die Bewertung kann regelmäßig sowie anlassbezogen erfolgen, insbesondere bei Änderungen des Verwendungszwecks, der Interaktionsgestaltung, der Personalisierungs- oder Empfehlungsfunktionen oder der betroffenen Nutzergruppen. Die im Betrieb beobachteten Indikatoren, Bewertungsergebnisse, Abweichungen und ergriffenen Maßnahmen können für den jeweiligen Bewertungszeitraum nachvollziehbar dokumentiert werden.

<!-- p. 31 -->

#### GCS.5.2 Anfechtungs- und Korrekturmechanismen verankern

**Kriterium:** Verantwortungsträger soll Mechanismen zur Verwerfung, Anfechtung, Korrektur oder Unterbrechung von Entscheidungen und Ausgaben des KI-Systems durch Nutzende oder betroffene Personen verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass wirksame Eingriffs- und Anfechtungsmechanismen technisch fundiert bereitgestellt werden, damit Fehlentscheidungen begrenzt, Schäden vermieden und menschliche Aufsicht zuverlässig ermöglicht werden können. Dazu kann eine risikobasierte, zweck- und adressatengerechte Konzeption und Implementierung gehören; ein Widerspruchsworkflow mit Einreichoption z. B. per Formular und Bearbeitungsstatus kann vorgesehen werden. Die technische Weiterleitung an eine qualifizierte und autorisierte natürliche Person zur Überprüfung von Entscheidungen und Ausgaben kann implementiert werden. Die überprüfende Person sollte von der Funktion unabhängig sein, die für die angefochtene Entscheidung oder Ausgabe verantwortlich ist. Soweit eine organisatorische Unabhängigkeit nicht umsetzbar ist, können die Gründe sowie geeignete kompensierende Maßnahmen dokumentiert werden. Eine Not-Aus-Funktion kann das System in einen sicheren Zustand versetzen. Ergänzend dazu kann eine interaktive grafische Nutzeroberfläche die Auslösung und Nachverfolgung der genannten Aktionen unterstützen.

**Betreiber:** Ziel ist es, dass betroffenen Personen und Nutzenden im konkreten Einsatzkontext wirksame Eingriffsrechte eröffnet werden und bei Bedarf zeitnah eingegriffen werden kann. Dazu können Mechanismen betrieblich risikoadäquat konfiguriert und zugänglich gemacht werden; ein Widerspruchsformular kann bereitgestellt und eingehende Anfechtungen können bearbeitet werden. Menschliche Überprüfungen durch qualifizierte, autorisierte Personen können organisatorisch sichergestellt werden. Die überprüfende Person sollte von der Funktion unabhängig sein, die für die angefochtene Entscheidung oder Ausgabe bzw. den zugrunde liegenden betrieblichen Entscheidungsprozess verantwortlich ist. Soweit eine organisatorische Unabhängigkeit nicht umsetzbar ist, können die Gründe sowie geeignete kompensierende Maßnahmen dokumentiert werden. Die Not-Aus-Funktion kann aktiv geschaltet, Zuständigkeiten und Verfahren können festgelegt und regelmäßig geübt werden. Ergänzend dazu können interaktive Benutzeroberflächen verfügbar gemacht und deren Nutzung überwacht werden, um Wirksamkeit und Erreichbarkeit sicherzustellen.

<!-- p. 32 -->

#### GCS.5.3 Qualitätsmanagementprozess für Human Agency & Oversight

**Kriterium:** Verantwortungsträger soll Qualitätsmanagementprozess für Human Agency & Oversight verankern.

**Abhängigkeit:** GCS.3.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, Aufsichtskriterien einschließlich Rollen, Prozessen und Absicherungsmechanismen für Human Agency und Human Oversight festzulegen und nachvollziehbar zu machen. Dazu können Fachkundige die Bewertung auf Basis der Risikobeurteilung und identifizierter Normen und Rechtsvorgaben durchführen; Aufgabe, Nutzungskontext und Risiken einschließlich rechtlicher Risiken können analysiert werden. Bedürfnisse für effektive Human Oversight und zur Sicherung der Human Agency können abgeleitet werden, z. B. Qualifikation, Zeitfenster und Informationslage. Technische Vorkehrungen für menschliche Kontrolle und Eingriffsfähigkeit können in die Systemarchitektur eingebettet werden, z. B. Unterbrechungsmöglichkeiten, Bestätigungsschritte und

Informationsdarstellungen zur Entscheidungsunterstützung. Zur Bewertung der Wirksamkeit menschlicher Aufsicht können risikoadäquate Metriken und zugehörige Schwellenwerte festgelegt werden, z. B. die Häufigkeit menschlicher Eingriffe, der Anteil durch die überprüfende Person bestätigter, geänderter oder verworfener Systemvorschläge sowie die Zeitspanne bis zu einer menschlichen Entscheidung. Die Auswahl und Bewertung der Metriken kann insbesondere die im Risikomanagement identifizierten Risiken wie Automation Bias und übermäßiges Vertrauen in Systemausgaben berücksichtigen. Hierfür können Eingriffs-, Übersteuerungs- und Bestätigungsereignisse durch das KI-System in maschinenlesbarer Form erfasst und den Betreibern so bereitgestellt werden, dass diese die Metriken für ihren jeweiligen Einsatzkontext bestimmen können. Ergänzend dazu können Ergebnisse samt begründetem Autonomiegrad, Kontrollpunkten und Eskalationswegen dokumentiert werden; Annahmen und Grenzen sind zweckmäßig festzuhalten.

**Betreiber:** Ziel ist es, dass Human Oversight und Human Agency im Einsatzkontext wirksam umgesetzt und aufrechterhalten werden. Dazu können die vom Anbieter vorgesehenen Kontrollmechanismen aktiviert, konfiguriert und in betriebliche Abläufe integriert werden; Kontrollpunkte können an den konkreten Nutzungskontext und die Risikolage angepasst werden. Qualifiziertes Personal kann für die Überwachungsaufgaben benannt und geschult werden; ausreichende Zeitfenster, Informationslage und Entscheidungskompetenz sind empfehlenswert. Ergänzend dazu können Wirksamkeit und Angemessenheit der Human Oversight regelmäßig und anlassbezogen überprüft werden, z. B. durch Stichproben, strukturiertes Feedback der überwachenden Personen sowie anhand risikoadäquater Metriken und Schwellenwerte. Hierzu können insbesondere die Häufigkeit menschlicher Eingriffe, der Anteil bestätigter, geänderter oder verworfener Systemvorschläge und die Zeitspanne bis zu einer menschlichen Entscheidung ausgewertet werden. Die Ergebnisse können mit den im Risikomanagement identifizierten Risiken, insbesondere Automation Bias und übermäßigem Vertrauen in Systemausgaben, abgeglichen werden; Anpassungsbedarf kann dokumentiert und an den Anbieter zurückgemeldet werden.

<!-- p. 33 -->

#### GCS.5.4 Kompetenz- und Schulungsprozess verankern

**Kriterium:** Verantwortungsträger soll Kompetenz- und Schulungsprozess für erforderliche Schulungsmaßnahmen für alle an den von ihm verantworteten Phasen des KI-Lebenszyklus beteiligten Personen, einschließlich rollenbasierter Schulungen, praktischer Übungen zur Stärkung der Cybersicherheitskompetenzen und des Risikobewusstseins sowie Sicherheitsbewusstseinsschulungen verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Entwicklung, Qualitätssicherung und Integration durch fachlich befähigte Personen erfolgen. Dazu können Rollen- und Kompetenzprofile definiert, Qualifikationsmatrizen geführt und Kompetenzlücken über Assessments identifiziert werden; darauf aufbauend können Schulungspläne, Einarbeitung und kontinuierliche Fortbildung erfolgen, z. B. zu KI-Sicherheit, Risikomanagement und Robustness. Praktische Übungen zur Stärkung der Cybersicherheitskompetenzen und des Risikobewusstseins sowie Sicherheitsbewusstseinsschulungen können eingebunden werden. Nachweise wie Zertifikate, Teilnahmebestätigungen und Praxisnachweise können versioniert dokumentiert werden. Ergänzend dazu können auch Personen mit Aufsichtsaufgaben im Entwicklungsprozess sowie relevante Akteure entlang der Lieferkette berücksichtigt werden.

**Betreiber:** Ziel ist es, dass Einsatz, Betrieb und Aufsicht des KI-Systems kompetent und verantwortungsgerecht erfolgen. Dazu können Rollen und Verantwortlichkeiten definiert und mit Qualifikationsanforderungen hinterlegt werden; Schulungen können Systemgrenzen, Risiken, Bias, Sicherheitsvorgaben, Überwachung, Vorfall- und Änderungsmanagement abdecken. Praktische Übungen zur Stärkung der Cybersicherheitskompetenzen und Sicherheitsbewusstseinsschulungen können eingeplant werden. Für Aufsichtsrollen können Entscheidungsgrundlagen, Eskalationswege und Eingriffsmöglichkeiten adressiert werden. Ergänzend dazu können Schulungs- und Qualifikationsnachweise geführt sowie regelmäßige Auffrischungen und Rezertifizierungen geplant werden.

<!-- p. 34 -->

## 3 Design, Entwicklung und Integration (DEI)

Im Folgenden werden Maßnahmen aufgeführt, die einen geregelten Rahmen für die Datenbeschaffung, Datenaufbereitung und Modellentwicklung schaffen sollen, indem sie die qualitätsgesicherte, nachvollziehbare und reproduzierbare Gewinnung, Dokumentation und Verarbeitung von Daten ebenso adressieren wie die Auswahl, das Training und die sichere Integration eigener und externer Modelle.

### DEI.1 Datenakquisition (Acquire)

#### DEI.1.1 Datenmanagementprozess verankern

**Kriterium:** Verantwortungsträger soll Datenmanagementprozess bestehend aus Festlegung der Datenanforderungen, Datenplanung, Beschaffung oder Erhebung, Dokumentation relevanter Datenmerkmale, Herkunft und Versionen, Datenaufbereitung, kontrollierter Bereitstellung, Speicherung und Aufbewahrung, Protokollierung relevanter Datenstände zur Reproduzierbarkeit sowie Archivierung, Löschung und Datenstilllegung verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Daten über den gesamten KI-Lebenszyklus konsistent, zweckgebunden und geschützt gehandhabt werden. Dazu kann ein Rahmenwerk Standards für Datenstrukturen und Schnittstellen festlegen; Nutzungszwecke und Aufbewahrungsfristen können definiert, Schutzmaßnahmen und Zugangsmanagement beschrieben werden. Bei Reinforcement Learning können auch Zustands-Aktions-Relationen einschließlich Übergangswahrscheinlichkeiten zu anderen Umgebungszuständen, Agentenrichtlinien und dynamisch durch die Umgebung erzeugte Daten abgedeckt werden. Ergänzend dazu sind Herkunft, Qualität und Verteilung dieser Datentypen zweckmäßig zu adressieren.

**Betreiber:** Ziel ist es, dass Betriebs- und Eingabedaten im Einsatzkontext konsistent, zweckgebunden und geschützt gehandhabt werden. Dazu können Datenanforderungen für den operativen Betrieb definiert und Datenquellen regelmäßig auf Eignung und Qualität geprüft werden; Aufbereitung, Bereitstellung und Speicherung können dokumentierten Standards folgen. Aufbewahrungsfristen und Löschkonzepte können festgelegt und umgesetzt werden; Zugangsmanagement und Integritätsprüfungen sind empfehlenswert. Ergänzend dazu können relevante Datenstände zur Reproduzierbarkeit protokolliert und Auffälligkeiten oder Qualitätsabweichungen an den Anbieter zurückgemeldet werden.

<!-- p. 35 -->

#### DEI.1.2 Datenmanagementprozess für Trainingsdaten

**Kriterium:** Verantwortungsträger soll Datenmanagementprozess für Trainingsdaten verankern **. Abhängigkeit:** DEI.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Trainingsdaten so ausgewählt, aufbereitet und dokumentiert werden, dass sie das angestrebte Modellverhalten geeignet abbilden und über den Lebenszyklus nachvollziehbar und reproduzierbar bleiben. Dazu können Eignung, Qualität, Repräsentativität und Abdeckung der Trainingsdaten gegenüber dem Anwendungsbereich bewertet sowie die Qualität von Annotationen/Labels sichergestellt werden. Datenkategorien und Aufbewahrungsfristen können festgelegt, die Protokollierung der Trainingsdatenstände entworfen und der Zugriff auf Trainings- und Testdaten nach Inbetriebnahme organisatorisch und technisch geregelt werden. Die Reproduzierbarkeit kann durch Versionierung von Modellen, Hyperparametern, Zufallsinitialwerten und Pipelinekonfigurationen sichergestellt werden. Ergänzend dazu sind Verfahren zum sicheren Löschen zu konzipieren; die Angemessenheit der Maßnahmen kann risikobasiert begründet und dokumentiert werden. Weitere Hinweise hierzu können der QUAIDAL Produktreihe des BSI entnommen werden.

<!-- p. 36 -->

#### DEI.1.3 Datenmanagementprozess für Validierungsdaten

**Kriterium:** Verantwortungsträger soll Datenmanagementprozess für Validierungsdaten verankern **. Abhängigkeit:** DEI.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass der Anbieter Validierungsdaten so bereitstellt, dass sie repräsentativ, unabhängig von den Trainingsdaten und reproduzierbar sind, damit Modellauswahl und Hyperparameter-Tuning belastbar erfolgen können. Dazu kann die Abgrenzung der Validierungsdaten von Trainings- und Testdaten klar definiert und über Daten-Splitting-Strategien (z. B. Hold-out, k-Fold-Cross-Validation) abgesichert werden; eine Überschneidung mit Trainingsdaten (Data Leakage) kann gezielt vermieden werden. Die Repräsentativität gegenüber dem Anwendungsbereich kann geprüft und dokumentiert werden; Transformationsschritte können konsistent zu den Trainingsdaten angewendet, aber separat protokolliert werden. Der Umgang mit fehlenden Werten und Klassenungleichgewicht kann begründet und seine Auswirkung auf die Validierungsgüte bewertet werden. Weitere Hinweise hierzu können der QUAIDAL Produktreihe des BSI entnommen werden.

<!-- p. 37 -->

#### DEI.1.4 Datenmanagementprozess für Testdaten

**Kriterium:** Verantwortungsträger soll Datenmanagementprozess für Testdaten verankern.

**Abhängigkeit:** DEI.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Testdaten so bereitgestellt und dokumentiert werden, dass sie eine unabhängige, belastbare und nachvollziehbare Bewertung der Anforderungserfüllung des Modells ermöglichen. Dazu kann die Unabhängigkeit der Testdaten von Trainings- und Validierungsdaten sichergestellt werden, um Data Leakage und überoptimistische Ergebnisse zu vermeiden; die Repräsentativität gegenüber dem vorgesehenen Anwendungsbereich kann geprüft und dokumentiert werden. Die Dokumentation kann den Bezug zur Datenplanung und zu Datenqualitätsprinzipien herstellen sowie Eigentum, Verantwortlichkeiten, Lizenzen und Nutzungsrechte festhalten. Wesentliche Datenattribute können beschrieben werden, z. B. Herkunft, potenzieller Bias, Konsistenz, Verlässlichkeit, Validität, Datentypen, Schema, Format und Rauschanteil; Quelle und Vertrauenswürdigkeit jeder Datenquelle können bewertet und Erhebungsprozess sowie -methode erläutert werden, z. B. menschliche Erhebung, Sensoren, Umfragen oder Datenströme. Ergänzend dazu ist bei Personendaten der ursprüngliche Erhebungszweck zu vermerken.

<!-- p. 38 -->

### DEI.2 Datenvalidierung & Qualitätschecks

#### DEI.2.1 Datenqualitätsprozess verankern

**Kriterium:** Verantwortungsträger soll Datenqualitätsprozess für Datenanforderungen und Datenqualitätsmanagement über den gesamten Datenlebenszyklus bestehend aus risikobasierter Festlegung von Qualitätskriterien, Metriken und Akzeptanzschwellen, Prüfung der Daten gegen die festgelegten Kriterien, Bewertung von Abweichungen und Lücken, Umsetzung von Korrektur- und Mitigationsmaßnahmen, nachvollziehbarer Dokumentation der Anforderungen, Methoden, Ergebnisse, Entscheidungen und Restrisiken sowie kontinuierlicher Überwachung und Re-Evaluation verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, Nachvollziehbarkeit, Reproduzierbarkeit und Eignung der Trainings-, Validierungsund Testdaten über den Lebenszyklus herzustellen. Dazu können Qualitätsdimensionen wie Genauigkeit, Konsistenz, Vollständigkeit und Aktualität erfasst werden; benötigte Merkmale, Datenvolumen, statistische Kenngrößen und Repräsentativität können definiert werden. Einschluss- und Ausschlusskriterien, Umgang mit Unsicherheit, Annotationsvorgaben mit Qualitätssicherung sowie Leitlinien zu synthetischen Daten können enthalten sein; ein Bezug zu Regulatorik ist zweckmäßig. Ergänzend dazu können regelmäßige Reviews und eine nachvollziehbare Dokumentation von Methoden, Ergebnissen, Entscheidungen und Restrisiken erfolgen.

**Betreiber:** Ziel ist es, dass die im Betrieb verwendeten Eingabedaten zum vorgesehenen Einsatzzweck passen und im Einklang mit den Vorgaben des Anbieters verwendet werden. Dazu können die bereitgestellten Anforderungen und Hinweise zu Datenmerkmalen, zulässigen Eingaben sowie Aktualität und Vollständigkeit auf die operativ eingesetzten Daten angewendet werden. Geeignete Überwachungsund Validierungsrhythmen sind empfehlenswert, um Abweichungen bei der Datenqualität im laufenden Betrieb frühzeitig zu erkennen. Prozesse zur Erfassung, Priorisierung und Behebung entsprechender Befunde können eingerichtet werden.

<!-- p. 39 -->

#### DEI.2.2 Datenqualitätsprozess zur Sicherstellung der Vollständigkeit und Abdeckung

**Kriterium:** Verantwortungsträger soll Datenqualitätsprozess zur Sicherstellung der Vollständigkeit und Abdeckung der relevanten Datensätze verankern.

**Abhängigkeit:** DEI.2.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass die Vollständigkeit und Abdeckung der relevanten Datensätze so gestaltet werden, dass Modelle auf hinreichend repräsentativer Datenbasis entwickelt werden und Qualitätsrisiken frühzeitig sichtbar sind. Dazu kann eine Definition erwarteter Attribute und Entitätsinstanzen für den Anwendungsfall gehören; Prüfungen auf Datenvollständigkeit können implementiert werden, einschließlich Analyse fehlender Werte nach Verlustschema (MCAR, MAR, MNAR). Die Abdeckung relevanter Merkmale kann systematisch geprüft werden; statistische Grundauswertungen können Lücken auf Datensatz-, Spalten- und Datenpunktebene identifizieren. Ergänzend dazu können domänenspezifische Gesamtheitskriterien berücksichtigt werden, z. B. die Vollständigkeit von Labels bei Bilderkennung. Die relevanten Datensätze und Bezugspunkte der Abdeckung können aus dem vorgesehenen Verwendungszweck und Anwendungsbereich abgeleitet werden und insbesondere Zielpopulation, Betriebsbedingungen, Merkmale und relevante Teilgruppen umfassen. Weitere Hinweise hierzu können der QUAIDAL Produktreihe des BSI entnommen werden.

**Betreiber:** Ziel ist es, dass im Betrieb nur qualitativ hinreichende Eingabedaten genutzt werden und dadurch unzuverlässige Ergebnisse sowie Folgerisiken vermieden werden. Dazu können Eingabedaten gegen die vom Anbieter dokumentierten Attributanforderungen auf Vollständigkeit geprüft werden; Prozesse zur Erkennung unvollständiger Daten können eingerichtet werden. Bei Befunden kann die Verarbeitung verhindert oder an definierte Stellen eskaliert werden. Wiederkehrende Vollständigkeitsmängel können dokumentiert werden; Rückmeldungen an den Anbieter oder vorgelagerte Datenlieferanten können strukturiert erfolgen, um Ursachen zu beheben und die Datenqualität nachhaltig zu verbessern. Die Abdeckung der betrieblichen Eingabedaten kann hinsichtlich des vorgesehenen Nutzungskontexts, der Betriebsbedingungen und relevanter Teilgruppen überprüft werden. Weitere Hinweise hierzu können der QUAIDAL Produktreihe des BSI entnommen werden.

<!-- p. 40 -->

### DEI.3 Datendokumentation & Lineage

#### DEI.3.1 Data Provenance Prozess verankern

**Kriterium:** Verantwortungsträger soll Data Provenance Prozess für die Dokumentation und Rückverfolgbarkeit von Datenquellen über den gesamten Datenlebenszyklus, bestehend aus der Festlegung von Anforderungen an Datenquellen und deren Beschaffung, Bewertung der Eignung, Vertrauenswürdigkeit und Integrität der Quellen, Erfassung und Pflege von Herkunfts-, Verarbeitungs- und Versionsinformationen, regelmäßiger Überprüfung von Beschaffung und Nutzung sowie nachvollziehbarer Dokumentation von Bewertungen, Nachweisen und Änderungen verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Datenquellen und deren Historie für Trainings-, Validierungs- und Testdaten lückenlos nachvollziehbar gemacht und die Bereitstellung rechtssicher gestaltet werden kann. Standards und Metadatenmodelle können Herkunft, Kontext und Transformationen abbilden; Dokumentation von z. B. Imputation, Normalisierung und Encoding ist zweckmäßig. Kataloge können Audits unterstützen. Zugriffssteuerung, Einwilligungs- und Lizenzverwaltung sowie Funktionstrennung können Missbrauchsrisiken verringern. Eine Integration mit Data Governance und ETL-Werkzeugen ist empfehlenswert; regelmäßige Audits, Monitoring und geschützte Protokolle können Compliance unterstützen. Ergänzend dazu ist eine lebenszykluskonforme Löschung von Provenienzdaten erstrebenswert. Automatisierte Lineage, Versionierung und manipulationsgeschützte Protokolle können abhängig vom Schutzbedarf durch technisch überprüfbare, beispielsweise kryptografische Herkunfts- und Integritätsnachweise wie Signaturen, Hashes oder vertrauenswürdige Zeitstempel ergänzt werden. Für Medieninhalte können zudem etablierte Herkunftsstandards wie C2PA berücksichtigt werden. Weitere Hinweise hierzu können der QUAIDAL Produktreihe des BSI entnommen werden.

**Betreiber:** Ziel ist es, dass Datenquellen und deren Historie für Betriebs- und Eingabedaten im Einsatzkontext nachvollziehbar dokumentiert und rückverfolgbar gehalten werden. Dazu können Herkunft, Kontext und Verarbeitungsschritte eingehender Daten erfasst und mit Metadaten versehen werden; Versionierung und Änderungshistorie sind zweckmäßig. Automatisierte Protokollierung und Checksums können die Integrität von Eingabedaten absichern; Datenquellen können regelmäßig auf Eignung, Vertrauenswürdigkeit und Aktualität geprüft werden. Zugriffssteuerung und Funktionstrennung können Manipulationsrisiken verringern. Ergänzend dazu können relevante Provenienzinformationen an den Anbieter zurückgespielt werden, z. B. bei Auffälligkeiten oder Quellenänderungen; eine lebenszykluskonforme Aufbewahrung und Löschung von Herkunftsnachweisen ist empfehlenswert. Für Betriebs- und Eingabedaten können abhängig vom Schutzbedarf technisch überprüfbare Herkunfts- und Integritätsnachweise eingesetzt werden, soweit deren Erhebung und Verarbeitung im Einflussbereich des Betreibers liegen. Wenn der Anbieter Angaben zur Herkunft, Version oder Integrität von Daten, Modellen oder Artefakten macht, kann der Betreiber diese Angaben mit technischen Mitteln verifizieren, sofern technisch möglich. Weitere Hinweise hierzu können der QUAIDAL Produktreihe des BSI entnommen werden.

<!-- p. 41 -->

### DEI.4 Baseline/Heuristik & Modellansatz festlegen

#### DEI.4.1 Entwicklungsprozess verankern

**Kriterium:** Verantwortungsträger soll Entwicklungsprozess zur Erfüllung der definierten Qualitätsmerkmale und -ziele bestehend aus Anforderungsanalyse und Konzeption sowie begründeter Auswahl von Methodik, Algorithmen und Modellen, Designentscheidungen für Architektur und Funktion, Entwicklung und Training, Validierung und Verifikation, Freigabe und Auslieferung sowie nachvollziehbarer Dokumentation über alle Phasen und bei teilautonomer oder autonomer Übernahme von Entwicklungsaufgaben durch KI zusätzlich mit nach Automatisierungsgrad und Risiko festgelegten menschlichen Prüf- und Freigabepunkten, nachvollziehbarer Dokumentation KI-seitig vorgenommener Änderungen und getroffener Entwicklungsentscheidungen sowie Maßnahmen zum Integritätsschutz der Entwicklungs- und Evaluationsumgebung verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass die Entwicklung des KI-Systems einem strukturierten und phasenübergreifend nachvollziehbaren Vorgehen folgt, das Qualität, Sicherheit und regulatorische Nachweisführung von der Konzeption bis zur Auslieferung trägt. Dazu kann der Prozess an etablierten Vorgehensmodellen orientiert werden, z. B. MLOps-Referenzarchitekturen, und in das übergreifende Qualitäts- und

Änderungsmanagement integriert werden. Klare Übergabekriterien zwischen den Phasen sind zweckmäßig, ebenso eine durchgängige Verknüpfung zwischen Anforderungen, Designentscheidungen, Trainingsläufen, Validierungsergebnissen und Freigaben. Ergänzend dazu sind Reproduzierbarkeit von Trainingsläufen, Versionierung von Daten, Code und Modellartefakten sowie eine risikoadäquate Tiefe der Phasendokumentation erstrebenswert; eine frühzeitige Einbindung von Sicherheits-, Datenschutz- und Compliance Anforderungen unterstützt die Auslieferungsfähigkeit.

<!-- p. 42 -->

### DEI.5 Integration externer Modelle

#### DEI.5.1 KI-System-Architektur dokumentieren

**Kriterium:** Verantwortungsträger soll Architektur des KI-Systems bestehend aus den KI-Komponenten und ihrer Rolle im Kontext des Systemzwecks, der Hard- und Software-Einbettung samt zugehöriger Anforderungen, den Schnittstellen für Nutzende und zu angebundenen Systemen, den Informationsflüssen zwischen den Systembestandteilen und der Begründung der Architekturwahl dokumentieren.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass die Systemarchitektur so nachvollziehbar dokumentiert wird, dass Integrationsfähigkeit, Wartbarkeit und eine sichere Weiterentwicklung über den Lebenszyklus hinweg unterstützt werden. Die Dokumentation kann so detailliert ausfallen, dass die Zusammenhänge zwischen den Bausteinen und ihr Zusammenwirken im Hinblick auf den Systemzweck verständlich werden; Darstellungsmittel wie Architekturdiagramme, Komponenten- und Datenflussmodelle können die Nachvollziehbarkeit erhöhen. Die Hard- und Software-Einbettung samt zugehöriger Anforderungen sowie die Schnittstellen für Nutzende und zu angebundenen Systemen können beschrieben und die Informationsflüsse zwischen den Systembestandteilen dargestellt werden. Bei der Begründung der Architekturwahl können sicherheits- und qualitätsrelevante Zielkonflikte (z. B. zwischen Performance, Robustness und Wartbarkeit) nachvollziehbar dargelegt werden. Für eigenständige Anpassungen wie Online-Learning sind die Beschreibung der Rahmenbedingungen, Grenzen und Kontrollpunkte zweckmäßig, damit unkontrollierte Veränderungen vermieden werden. Ergänzend dazu kann die Architekturdokumentation versioniert und bei wesentlichen Änderungen aktualisiert werden, sodass sie konsistent zum tatsächlichen Systemstand bleibt.

<!-- p. 43 -->

#### DEI.5.2 Nutzung vortrainierter Modelle dokumentieren

**Kriterium:** Verantwortungsträger soll Nutzungsbegründung vortrainierter Modelle bestehend aus der Begründung der Eignung für die vorgesehene Aufgabe, der Bewertung der Dienstgütevereinbarungen (insbesondere Verfügbarkeit, Skalierbarkeit und Performance unter typischen Lastprofilen) sowie einer Ausstiegs- und Kontinuitätsstrategie unter risikobasierter Einbeziehung vertraglicher Zusicherungen der Subdienstleister einschließlich Rückfalloptionen, Migrationspfaden und Daten- bzw. Artefaktportabilität dokumentieren.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, Nachvollziehbarkeit der Modellwahl und Betriebsfähigkeit bei Drittanbieterabhängigkeit zu sichern. Dazu kann die Dokumentation begründen, warum ein vortrainiertes Modell für die Aufgabe geeignet ist, z. B. Domänenabdeckung, Kosten-Nutzen. Eine Bewertung der Dienstgütevereinbarungen ist sinnvoll, insbesondere Verfügbarkeit, Skalierbarkeit und Performance unter typischen Lastprofilen. Ergänzend dazu ist eine Ausstiegs- und Kontinuitätsstrategie zweckmäßig; dazu können Rückfalloptionen, Migrationspfade und Daten- bzw. Artefaktportabilität beschrieben werden, z. B. Modellbeschreibungen, Zwischenstände und Tokenisierer. Bei der Verwendung vortrainierter Drittmodelle kann darauf geachtet werden, dass keine Duplikate zwischen den Test-, Trainings- und Validierungsdaten vorliegen.

<!-- p. 44 -->

#### DEI.5.3 Vorgelagerte KI-Produkte dokumentieren

**Kriterium:** Verantwortungsträger soll Identifikation der direkt genutzten vorgelagerten KI-Produkte bestehend aus der Angabe, ob und welche vorgelagerten KI-Produkte eingebunden sind (mit Informationen auf Ebene von System, Modell, Datensatz, Infrastruktur, sowie Informationen in den Bereichen Sicherheit und KPIs), der Beschreibung der Integration und der bestehenden Datenflüsse sowie der Abgrenzung eigener Verantwortlichkeiten gegenüber denen der beteiligten Zulieferer, insbesondere bei der Behandlung von Vorfällen, dokumentieren.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, Abhängigkeiten zu vorgelagerten KI-Produkten transparent zu machen und deren Einfluss auf das Bewertungsobjekt nachvollziehbar zu halten. Dazu kann dokumentiert werden, ob und welche vorgelagerten KI-Produkte eingebunden sind; hilfreich sind Identifikationsmerkmale, Quelle, Lizenz- und Nutzungsbedingungen sowie verfügbare Konformitätsunterlagen. Ergänzend kann beschrieben werden, wie die Integration erfolgt, welche Datenflüsse bestehen und welche Änderungen am vorgelagerten Produkt vorgenommen wurden, z. B. Fine-Tuning oder Quantisierung.

<!-- p. 45 -->

## 4 Verifikation und Validierung (VAV)

Im Folgenden werden Maßnahmen aufgeführt, die einen geregelten Rahmen für die belastbare Prüfung des KI-Systems schaffen sollen, indem sie die systematische Bewertung von Sicherheit und Robustness gegenüber KI-spezifischen Angriffsvektoren sowie die nachvollziehbare Absicherung der Anforderungserfüllung vor der Bereitstellung verankern.

### VAV.1 Security/Robustness Testing

#### VAV.1.1 Qualitätsmanagementprozess für KI-spezifische Cybersecurity

**Kriterium:** Verantwortungsträger soll Qualitätsmanagementprozess für KI-spezifische Cybersecurity inkl. der Bewertung der Angriffsfläche, des Ableitens von Angriffsszenarien und Testfällen, der Simulation von Angriffen sowie dem Umsetzen und Testen der Wirksamkeit von Gegenmaßnahmen verankern.

**Abhängigkeit:** GCS.3.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass risikobasierte und überprüfbare Anforderungen die Sicherheit des KI-Systems stützen und KI-spezifische Angriffsvektoren systematisch identifiziert und adressiert werden. Dazu können Anforderungen aus der Risikobewertung abgeleitet und in der Systembeschreibung verankert werden; dies umfasst nachteilige Szenarien, Mindestschutzniveaus sowie Resistenzgrade gegen spezifische Bedrohungen und Angriffe. Die Angriffsfläche des KI-Systems kann bewertet werden (z. B. Eingabe/Ausgabeschnittstellen, Modellzugriff, Trainings-/Inferenzpipeline); daraus können Angriffsszenarien und Testfälle abgeleitet werden, z. B. Evasion, Data Poisoning, Model Extraction (Model Stealing) oder Prompt Injection. Die Wirksamkeit der abgeleiteten Gegenmaßnahmen kann durch simulierte Angriffe (z. B. Adversarial Testing, Red Teaming) überprüft werden. Ergänzend dazu sind Cybersecurity-Metriken mit Zielwerten und Toleranzintervallen zweckmäßig; die Anforderungen sowie Szenarien, Ergebnisse und Maßnahmen können konsistent und nachvollziehbar dokumentiert und für nachgelagerte Akteure bereitgestellt werden, sodass Prüfungen und Nachweise effizient möglich sind.

**Betreiber:** Ziel ist es, dass die vom Anbieter definierten Sicherheitsanforderungen im Einsatzkontext wirksam umgesetzt und überwacht werden und KI-spezifische Angriffsvektoren im eigenen Einsatzumfeld aktiv geprüft werden. Dazu können die dokumentierten Mindestschutzniveaus und Resistenzgrade auf die konkrete Einsatzumgebung angewendet und bei Bedarf um kontextspezifische Bedrohungsszenarien ergänzt werden. Cybersecurity-Metriken können operativ überwacht und gegen die definierten Zielwerte und Toleranzintervalle geprüft werden; Abweichungen können dokumentiert und eskaliert werden. Regelmäßige Sicherheitsprüfungen im Betrieb können durchgeführt werden, wobei Bedrohungsinformationen und Beobachtungen aus dem produktiven Betrieb herangezogen werden können, um Angriffsszenarien abzuleiten und zu simulieren (z. B. Adversarial Testing, Red Teaming). Ergänzend dazu können Erkenntnisse in das betriebliche Risikomanagement einfließen und an den Anbieter zurückgespielt werden.

<!-- p. 46 -->

## 5 Deployment (DEP)

Im Folgenden werden Maßnahmen aufgeführt, die einen geregelten Rahmen für die kontrollierte Überführung des KI-Systems in den produktiven Betrieb schaffen sollen, indem sie sicherstellen, dass ausschließlich autorisierte und geprüfte Änderungen über geregelte Change-, Test- und Freigabeverfahren wirksam werden.

### DEP.1 Deployment-Plan & Release

#### DEP.1.1 Change-Management und Freigabeverfahren verankern

**Kriterium:** Verantwortungsträger soll Change-Management-, Test- und Freigabeverfahren für die produktive Nutzung ausschließlich autorisierter und freigegebener Änderungen der KI-Anwendung verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass robuste Change-, Test- und Freigabeprozesse verankert werden, um nur autorisierte, geprüfte Änderungen sicher in die Produktion zu bringen und Rückverfolgbarkeit sowie Betriebssicherheit zu gewährleisten. Dazu kann das Definieren und Dokumentieren von Verfahren für Change, Test und Freigabe gehören; Änderungen können klassifiziert, autorisiert und nach Vier-Augen-Prinzip/Funktionstrennung behandelt werden. Vor dem Rollout kann getestet, validiert und die Abnahme dokumentiert werden. Release- und Deployment-Prozesse können Versionierung, Rollback und Migrationsschritte enthalten. Verfahren für Installation und Überwachung von Modelländerungen sowie operatives Performance- und Driftmonitoring inkl. Alarmierung können eingerichtet werden; Nachweise können revisionssicher gespeichert werden. Ergänzend dazu können Notfall- und Standard-Changes inkl. CAB und Ausnahmen geregelt, Zugriffe kontrolliert und Änderungen an Stakeholder kommuniziert werden.

**Betreiber:** Ziel ist es, dass Änderungen am KI-System im eigenen Einsatzkontext kontrolliert eingeführt werden, sodass ausschließlich autorisierte und geprüfte Änderungen produktiv wirksam werden und die Betriebssicherheit durchgängig gewährleistet bleiben kann. Dazu kann die Etablierung eines dokumentierten und freigegebenen Change-Management-Prozesses gehören, der Änderungen klassifiziert, bewertet und nach Vier-Augen-Prinzip sowie Funktionstrennung autorisiert. Vor produktiver Übernahme von Anbieter-Updates, Konfigurationsanpassungen oder Modellwechseln können Tests in einer repräsentativen Umgebung durchgeführt und Abnahmen formal dokumentiert werden. Release- und Deployment-Verfahren können Versionierung, Rollback- und Migrationsschritte sowie definierte Wartungsfenster umfassen. Die Installation und Überwachung von Modelländerungen kann nachvollziehbar protokolliert werden; operatives Performance- und Driftmonitoring mit Alarmierung kann die frühzeitige Erkennung von Abweichungen unterstützen. Nachweise zu Tests, Freigaben und Rollouts können revisionssicher gespeichert werden; Notfall- und Standard-Changes inkl. Eskalations- und Ausnahmeprozessen können geregelt werden. Ergänzend dazu können Zugriffe auf produktive Systeme kontrolliert, relevante Änderungen intern kommuniziert und bei wesentlichen Abweichungen an den Anbieter rückgemeldet werden.

<!-- p. 47 -->

## 6 Betrieb und Überwachung (OPS)

Im Folgenden werden Maßnahmen aufgeführt, die einen geregelten Rahmen für den sicheren und überwachten Betrieb des KI-Systems schaffen sollen, indem sie die fortlaufende Überwachung von Performance, Robustness, Daten und Sicherheit, die Protokollierung relevanter Ereignisse, die Behandlung von Vorfällen sowie die geordnete Anpassung und Pflege des Systems im laufenden Einsatz verankern.

### OPS.1 Monitoring in Produktion

#### OPS.1.1 Datenmanagementprozess für Betriebs- und Eingabedaten

**Kriterium:** Verantwortungsträger soll Datenmanagementprozess für Betriebs- und Eingabedaten verankern.

**Abhängigkeit:** DEI.1.1

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass die im Betrieb anfallenden Daten so spezifiziert werden, dass Qualität, Nachvollziehbarkeit und Compliance auch im laufenden Einsatz sichergestellt werden können. Dazu können Anforderungen an Betriebs- und Eingabedaten, ein Datenmodell und eine Datenarchitektur sowie Vorgaben zu Protokollierung, Aufbewahrung und Löschung operativer Daten definiert werden. Verfahren zur laufenden Datenqualitätssicherung und zur Erkennung von Verteilungsverschiebungen (Drift) können beschrieben und Rollen, Ressourcen sowie Zuständigkeiten benannt werden. Ergänzend dazu sind die Erfüllung rechtlicher Vorgaben sowie Versionierung und Freigaben empfehlenswert.

**Betreiber:** Ziel ist es, dass Betriebs- und Eingabedaten im Einsatzkontext fortlaufend qualitätsgesichert, zweckgebunden und regelkonform gehandhabt werden. Dazu können Betriebsdaten regelmäßig auf Eignung, Qualität und Verteilungsverschiebungen geprüft, relevante Datenstände zur Reproduzierbarkeit protokolliert und Aufbewahrungs- sowie Löschkonzepte umgesetzt werden. Zugangsmanagement und Integritätsprüfungen sind empfehlenswert. Ergänzend dazu können Qualitätsabweichungen oder Auffälligkeiten dokumentiert und an den Anbieter zurückgemeldet werden.

<!-- p. 48 -->

#### OPS.1.2 Monitoring-Prozess verankern

**Kriterium:** Verantwortungsträger soll Monitoring-Prozess bestehend aus dem Definieren der Überwachungsobjekte sowie Metriken und Thresholds unter Beachtung des Qualitäts- und Risikomanagements, dem Implementieren der Überwachungsmechanismen, dem kontinuierlichen Erheben und Auswerten der Metriken, dem Bewerten von Abweichungen, dem Dokumentieren der Ergebnisse sowie dem mindestens jährlichen Überprüfen und Anpassen verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass das Monitoring als zusammenhängendes System ausgestaltet ist, das Erkenntnisse aus verschiedenen Beobachtungsdimensionen - z. B. Performance, Robustness, Sicherheit sowie Daten- und Konzeptdrift - konsistent zusammenführt, statt sie isoliert zu betrachten, und dadurch die Transparenz und Nachvollziehbarkeit des Systemverhaltens unterstützt. Eine Architektur mit gemeinsamer Telemetrie-Basis, abgestimmten Metrikdefinitionen und konsistenter Zeitbasis ist zweckmäßig; Risiko- und Schutzbedarf können die Granularität der Überwachung leiten. Ergänzend dazu sind eine Verzahnung mit Logging, Incident-Management und Risikomanagement sowie die Berücksichtigung von Falsch-Positiv- und Falsch-Negativ-Raten erstrebenswert. Werkzeugunterstützung mit Dashboards und automatischer Alarmierung kann die Bewertung von Abweichungen wirksam unterstützen.

**Betreiber:** Zweck der Anforderung ist es, dass das Monitoring im Einsatzkontext aussagekräftige Erkenntnisse liefert, die operative Entscheidungen tragen. Dazu kann der vom Anbieter vorgegebene Rahmen um kontextspezifische Metriken ergänzt werden, z. B. Geschäftskennzahlen oder fachliche Plausibilitätsprüfungen, die im Anbietermonitoring nicht abbildbar sind. Eine Integration in vorhandene IT-Monitoring- und SIEM-Landschaften ist zweckmäßig, ebenso klare Verantwortlichkeiten für die Auswertung. Ergänzend dazu sind die Vermeidung von Alarmmüdigkeit durch sinnvoll kalibrierte Schwellen sowie regelmäßige Reviews der Monitoring-Wirksamkeit erstrebenswert; Befunde können strukturiert an den Anbieter zurückgespiegelt werden.

<!-- p. 49 -->

#### OPS.1.3 Monitoring-Prozess für Robustness

**Kriterium:** Verantwortungsträger soll Monitoring-Prozess für Robustness des KI-Systems verankern **. Abhängigkeit:** OPS.1.2

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Robustnessschwächen des KI-Systems frühzeitig identifiziert und bewertet werden, sodass die Robustness gegen Störungen und ungünstige Eingabebedingungen erhalten bleibt. Dazu kann eine fortlaufende Beobachtung relevanter Robustnessaspekte erfolgen, z. B. Verhalten bei Eingabestörungen, Ausreißern, unvollständigen oder verrauschten Daten sowie bei Grenz- und Sonderfällen; Ergebnisse können zu Robustnessszenarien konsolidiert werden. Die Bewertung kann modell- und algorithmische Schwachstellen, betroffene Datenmerkmale sowie Umsetzungsreferenzen berücksichtigen. Ergänzend dazu sind geeignete technische Reaktionen zweckmäßig, z. B. erneutes Training, Anpassung des Einsatzbereichs oder Rückfalloption, jeweils mit Validierung und Freigabe. Darüber hinaus ist eine mindestens jährliche und anlassbezogene Neubewertung der Robustnessexposition erstrebenswert; bei Transfer Learning ist die Einbeziehung von Robustnessschwächen genutzter vortrainierter Modelle zweckmäßig.

**Betreiber:** Die Anforderung dient dazu, dass Robustnessrisiken im eigenen Einsatzumfeld fortlaufend erkannt und wirksam adressiert werden. Dazu können die vereinbarten Robustnessindikatoren produktiv überwacht und Beobachtungen aus dem produktiven Betrieb herangezogen werden, z. B. zum Verhalten bei untypischen, gestörten oder unvollständigen Eingaben. Relevante Veränderungen im Nutzungskontext, in Schnittstellen oder in den Eingabedaten können anlassbezogen bewertet und an den Anbieter zurückgespiegelt werden. Ergänzend dazu können Reaktionen gemäß Betriebshandbüchern ausgelöst werden, z. B. Aktivierung der Rückfalloption, Rücksetzmechanismus oder Anstoß eines erneuten Trainings beim Anbieter; aktualisierte Modelle können nach Freigabe übernommen werden. Mindestens jährliche und ereignisgetriebene Reviews sind erstrebenswert.

<!-- p. 50 -->

#### OPS.1.4 Monitoring-Prozess für Daten im Betrieb

**Kriterium:** Verantwortungsträger soll Monitoring-Prozess für die Daten des KI-Systems im Betrieb verankern.

**Abhängigkeit:** OPS.1.2

**Hinweis zum Kriterium**

**Betreiber:** Die Anforderung dient dazu, dass die Daten des KI-Systems im laufenden Einsatz hinsichtlich Qualität, Bias und Veränderungen kontinuierlich überwacht werden. Dazu können die vom Anbieter bereitgestellten Funktionen und empfohlenen Tests aktiv genutzt werden, z. B. Sanity Checks zur Erkennung von Model Drift sowie Prüfungen auf schädliche oder verzerrte Eingabedaten. Schwellenwerte für menschliche Überprüfung können konfiguriert und bei Abweichungen Gegenmaßnahmen ausgelöst werden. Ergänzend dazu ist eine strukturierte Rückmeldung an den Anbieter zweckmäßig, sofern systematische Probleme erkannt werden, die nicht eigenständig behoben werden können. Das Monitoring kann Ein- und Ausgaben einschließlich Daten aus angebundenen Systemen und Retrieval-Quellen sowie im Betrieb abgeleitete oder gespeicherte Daten umfassen.

<!-- p. 51 -->

#### OPS.1.5 Monitoring-Prozess für Performance

**Kriterium:** Verantwortungsträger soll Monitoring-Prozess für die Performance des KI-Systems verankern **. Abhängigkeit:** OPS.1.2

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass Abweichungen bei der Performance des KI-Systems im Betrieb früh erkannt werden und die Performance stabil gehalten wird, auch bei Modell- und Konzeptdrift. Dazu können geeignete Tests und Indikatoren bereitgestellt werden, z. B. Sanity Checks zur Überwachung der Performance-Grenzen sowie geeignete Indikatoren für Modell- und Konzeptdrift, abgrenzbar zu reiner Datendrift; Verfahren zur Datenerhebung können etabliert werden, z. B. Labels oder Ersatzsignale wie Rückmeldungen und Geschäftskennzahlen. Ein kontinuierlicher Testplan mit definierten Schwellwerten und menschlicher Überprüfung ist zweckmäßig, ebenso Mechanismen zur automatischen Beobachtung größerer Systemänderungen. Ergänzend dazu sind technische Reaktionen zweckmäßig, z. B. erneutes Training, Modellherabstufung, Anpassung des Einsatzbereichs oder Rückfalloption, jeweils mit Validierung und Freigabe. Darüber hinaus ist eine nachvollziehbare Argumentation empfehlenswert, dass die Maßnahmen die Performance angemessen erhalten. Für die Auswahl und Ausgestaltung geeigneter, nachvollziehbarer und reproduzierbarer Monitoring-Metriken können etablierte Methodiken, beispielsweise QUAIDAL, herangezogen werden. Weitere Hinweise hierzu können der QUAIDAL Produktreihe des BSI entnommen werden.

**Betreiber:** Ziel ist es, dass die Wirksamkeit der Performance-Maßnahmen im konkreten Einsatz bestätigt und bei Abweichungen oder Drift risikoadäquat reagiert wird. Dazu kann die fortlaufende Auswertung der bereitgestellten Sanity Checks und Drift-Indikatoren erfolgen; verfügbare Labels können gesammelt und bei Knappheit durch Ersatzsignale ergänzt werden, z. B. Rückmeldungen oder Geschäftskennzahlen. Es kann geprüft werden, ob die vom Anbieter dokumentierten Performance-Grenzen und Restrisiken im Betrieb bestätigt werden oder kontextbedingt neue Risiken entstehen. Ergänzend dazu können Reaktionen gemäß Betriebshandbüchern ausgelöst werden, z. B. Aktivierung der Rückfalloption, Rücksetzmechanismus oder Anstoß eines erneuten Trainings beim Anbieter; aktualisierte Modelle können nach Freigabe übernommen werden. Bei unzureichender Risikominderung sind Eskalation an den Anbieter, Anpassung der Nutzung oder vorübergehende Aussetzung des Betriebs zweckmäßig. Die Abgrenzung zu reiner Datendrift ist dabei empfehlenswert.

<!-- p. 52 -->

#### OPS.1.6 Monitoring-Prozess für KI-spezifische Cybersecurity

**Kriterium:** Verantwortungsträger soll Monitoring-Prozess für KI-spezifische Cybersecurity verankern **. Abhängigkeit:** OPS.1.2

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass KI-spezifische Sicherheitsrisiken in eine übergreifende Sicherheitsüberwachung eingebettet und neue Angriffsrisiken sowie sicherheitsrelevante Schwachstellen frühzeitig erkannt werden. Dazu kann eine Sicherheits-Telemetrie für KI-Komponenten aufgebaut werden, die modellbezogene Ereignisse, Ressourcen- und Infrastrukturanomalien sowie Zugriffs- und Abfragemuster erfasst; alarmbasierte Schwellen und Schweregrade für KI-typische Bedrohungsmuster können definiert werden. Ergänzend kann eine fortlaufende Beobachtung der Bedrohungslage mit regelmäßiger Recherche zum Stand der Technik erfolgen, deren Ergebnisse zu Bedrohungsszenarien konsolidiert werden können; dabei können modell- und algorithmische Schwachstellen, konkrete Angriffsvektoren, betroffene Datenmerkmale sowie Ziele, Wissen und Fähigkeiten potenzieller Angreifender berücksichtigt werden. Die Einbindung in die übergeordnete Sicherheitsüberwachung (z. B. SIEM, SOC-Prozesse) kann vorgesehen und mit Logging- und Incident-Management verzahnt werden. Eine mindestens jährliche und anlassbezogene Neubewertung der Risikoexposition ist erstrebenswert; bei Transfer Learning ist die Einbeziehung von Bedrohungen genutzter vortrainierter Modelle zweckmäßig. Die Umsetzung orientiert sich am Stand der Technik; einschlägige anerkannte Standards und Frameworks (z. B. BSI IT-Grundschutz) sind in ihrer jeweils aktuellen Fassung zu berücksichtigen.

**Betreiber:** Ziel ist es, dass KI-spezifische Sicherheitsereignisse im Betrieb zeitnah erkannt und in die eigene Sicherheitsüberwachung integriert werden sowie neue Sicherheitsrisiken und sicherheitsrelevante Schwachstellen fortlaufend bewertet werden. Dazu können die vom Anbieter bereitgestellten Sicherheitsund Telemetriefunktionen an die eigene SIEM-/SOC-Landschaft angebunden, Schweregrade und Schwellen feinjustiert und Alarme in definierte Reaktionsprozesse überführt werden. Ergänzend können Bedrohungsinformationen, eigene Sicherheitsmeldungen und Beobachtungen aus dem produktiven Betrieb herangezogen werden; relevante Veränderungen im Nutzungskontext, in Schnittstellen oder in der Bedrohungslage können anlassbezogen bewertet und an den Anbieter zurückgespiegelt werden. Mindestens jährliche und ereignisgetriebene Reviews sind erstrebenswert; abgeleitete Maßnahmen können konsistent mit den Vorgaben des Anbieters umgesetzt werden. Die Umsetzung orientiert sich am Stand der Technik; einschlägige anerkannte Standards und Frameworks (z. B. BSI IT-Grundschutz) sind in ihrer jeweils aktuellen Fassung zu berücksichtigen.

<!-- p. 53 -->

#### OPS.1.7 Monitoring-Prozess für sicherheitsrelevante Ereignisse in der Lieferkette

**Kriterium:** Verantwortungsträger soll Monitoring-Prozess für sicherheitsrelevante Ereignisse in der Lieferkette verankern.

**Abhängigkeit:** OPS.1.2

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass sicherheitsrelevante Ereignisse in der Lieferkette spezifisch beobachtet und so protokolliert werden, dass Herkunft, Wirkungspfad und betroffene Komponenten nachvollziehbar bleiben, da Veränderungen bei Datenquellen, vortrainierten Modellen oder eingebundenen Diensten unbemerkt das KI-System beeinträchtigen können. Dazu können lieferkettenspezifische Beobachtungspunkte etabliert werden, z. B. Integritätsprüfungen vortrainierter Modelle, Schwachstellen-Feeds für eingesetzte Modellbibliotheken, Schema- und Qualitätsüberwachung externer Datenquellen oder Statusmeldungen vorgelagerter API-Dienste. Ergänzend können lieferkettenbezogene Ereignisse erfasst werden, z. B. Bezug und Integritätsprüfungen vortrainierter Modelle, Versionswechsel externer Datenquellen, Sicherheitswarnungen zu eingesetzten Modellbibliotheken oder Authentifizierungsereignisse an Lieferantenschnittstellen; Kontextangaben zur Lieferantenidentität, zur betroffenen Komponente und zur Versionsherkunft sind dabei zweckmäßig. Eine Logstruktur, die eine Korrelation entlang der Lieferkette und mit einer Software-Bill-of-Materials for AI ermöglicht, ist erstrebenswert. Ergänzend dazu sind Threat-Intelligence-Quellen zu KI-Lieferketten zweckmäßig. Darüber hinaus ist eine periodische sowie eine anlassbezogene Neubewertung der Lieferkettentopologie empfehlenswert, sodass neue Abhängigkeiten und Risiken zeitnah in das Monitoring übernommen werden können.

**Betreiber:** Die Anforderung dient dazu, dass Veränderungen und Anomalien aus vorgelagerten Komponenten der Lieferkette frühzeitig im eigenen Einsatzkontext erkannt und mit ausreichendem forensischem Kontext erfasst werden. Dazu können Statusinformationen, Sicherheitsmeldungen und Updates des Anbieters und weiterer Lieferanten systematisch beobachtet und bewertet werden, z. B. zu Modellversionen, vortrainierten Komponenten oder integrierten Drittdiensten. Anomalien an Schnittstellen zu vorgelagerten Diensten können überwacht werden, z. B. ungewöhnliche Antwortzeiten, Schemaabweichungen oder Verfügbarkeitseinbrüche. Ergänzend können Interaktionen mit vorgelagerten Diensten konsistent protokolliert werden, z. B. Modellbezüge, Versionswechsel, eingehende Sicherheitsmeldungen sowie Authentifizierungs- und Integritätsereignisse an Lieferantenschnittstellen; eine zentrale Sammlung mit Bezug zur Lieferkettentopologie ist zweckmäßig. Aufbewahrung und Schutz der Protokolle entsprechend dem Risiko der Lieferkettenabhängigkeit sind erstrebenswert, sodass eine spätere Aufarbeitung von lieferkettenbezogenen Vorfällen möglich bleibt. Ergänzend dazu ist eine periodische Anpassung der Monitoring-Schwerpunkte an Veränderungen in der Lieferkette zweckmäßig.

<!-- p. 54 -->

#### OPS.1.8 Logging-Prozess verankern

**Kriterium:** Verantwortungsträger soll Logging-Prozess bestehend aus dem Festlegen der Protokollinhalte und Metadaten unter Berücksichtigung des Qualitäts- und Risikomanagements, dem Definieren von Aufbewahrungsfristen und Speicherstrukturen, dem Implementieren technischer und organisatorischer Schutzmaßnahmen, dem Erfassen und Speichern der Protokolldaten, dem Bereitstellen der Protokolldaten für das Monitoring zur Identifikation von Ereignissen und Vorfällen des KI-Systems sowie dem Überprüfen und Anpassen des Protokollierungskonzepts verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass die Protokollierung als belastbare Grundlage für Nachvollziehbarkeit, Fehleranalyse, Sicherheitsüberwachung und regulatorische Nachweise dient und dabei spezifische Anforderungen an KI-Systeme abdeckt. Eine Orientierung an etablierten Standards wie strukturierten Logformaten und einheitlichen Zeitbasen ist zweckmäßig. Ergänzend dazu ist eine sorgsame Abwägung zwischen Beweiskraft und schützenswerten Daten erstrebenswert, z. B. durch Pseudonymisierung sensibler Inhalte oder differenzierte Aufbewahrungsregeln. Die Interpretierbarkeit der Logs für Audits, automatisierte Auswertung und forensische Analyse ist ein zentrales Qualitätsmerkmal. Vertraulichkeit, Integrität und Manipulationsschutz der Logs können durch geeignete technische, kryptografische und organisatorische Maßnahmen unterstützt werden, beispielsweise durch hash-verkettete Append-only-Protokolle, Signaturen auf Ereignisebene oder inhaltsadressierte Speicherung, sodass nachträgliche Veränderungen erkennbar sind.

**Betreiber:** Zweck der Anforderung ist es, dass die Protokollierung den eigenen rechtlichen, organisatorischen und betrieblichen Anforderungen genügt und in die bestehende Log-Landschaft konsistent eingebettet ist. Dazu kann eine Anbindung an zentrale Log-Management- oder SIEM-Systeme erfolgen, ergänzt um Vorgaben zu Aufbewahrung, Zugriff und Löschung gemäß interner Richtlinien und rechtlicher Anforderungen oder branchenspezifische Aufbewahrungspflichten. Eine Trennung verschiedener Vertraulichkeitsstufen sowie Schutz vor unbefugtem Zugriff sind erstrebenswert. Ergänzend dazu sind regelmäßige Stichproben zur Vollständigkeit, eine bewusste Steuerung des Logvolumens sowie Prozesse zur revisionssicheren Beweissicherung im Vorfallsfall zweckmäßig.

<!-- p. 55 -->

### OPS.2 Incident Response & Rollback

#### OPS.2.1 Sicherheitsvorfallmeldeprozess verankern

**Kriterium:** Verantwortungsträger soll Sicherheitsvorfallmeldeprozess bestehend aus der Definition, Feststellung und Meldung schwerwiegender Vorfälle an zuständige Meldestellen innerhalb der Organisation sowie an die zuständigen externen Behörden unter Berücksichtigung der KI-Policy verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Zweck der Anforderung ist es, dass die Meldung schwerwiegender Vorfälle regulatorisch abgestimmt und fristgerecht erfolgt. Dazu können relevante Meldepflichten erhoben und unter Nutzung des für das Incident-Management festgelegten Klassifizierungsschemas in eine Taxonomie schwerwiegender Vorfälle überführt werden; die für den Bewertungsgegenstand maßgeblichen Kriterien und Schwellenwerte für die Einstufung als schwerwiegender Vorfall können dabei dokumentiert werden. Meldefristen, Vorlagen für Vorfallsakten sowie Verfahren zur Benachrichtigung von Betreibern, Nutzenden und ggf. betroffenen Personen sind zweckmäßig. Ergänzend dazu können Erkennungs- und Klassifizierungsmechanismen mit Schwellwerten ausgestaltet werden. Darüber hinaus sind Folgeberichte sowie die Dokumentation während Einspielen, Betrieb sowie Validierung und Überwachung erstrebenswert.

**Betreiber:** Ziel ist es, dass schwerwiegende Vorfälle erkannt, eskaliert und fristgerecht an zuständige Meldestellen gemeldet werden. Die Einstufung als schwerwiegender Vorfall kann auf dem für das Incident-Management festgelegten Klassifizierungsschema basieren und anhand dokumentierter, auf den konkreten Einsatzkontext bezogener Kriterien und Schwellenwerte erfolgen. Dazu können die Vorgaben des Anbieters auf den Einsatzkontext angepasst und Kontaktstellen sowie Eskalationswege intern und extern bereitgehalten werden. Ergänzend dazu sind Fristen gegenüber Aufsichtsstellen zu beachten; Vorfallsakten mit Beschreibung, Ursachenanalyse, Betroffenheit, Zeitlinie und Maßnahmen können geführt und Benachrichtigungen an Nutzende und ggf. betroffene Personen vorgesehen werden. Darüber hinaus sind Folgeberichte an Behörden zweckmäßig; Ergebnisse können an den Anbieter zurückgespielt werden.

<!-- p. 56 -->

#### OPS.2.2 Not-Aus und Fallback verankern

**Kriterium:** Verantwortungsträger soll Not-Aus- und Fallback-Mechanismen des KI-Produkts einschließlich fail-safe-Zuständen und -Verhalten sowie risikogerechte Ausstiegs- und Kontinuitätsmaßnahmen für relevante Betriebsunterbrechungen und Einschränkungen oder den Wegfall erforderlicher Komponenten und vorgelagerter Leistungen auf Grundlage einer Bewertung der entsprechenden Abhängigkeiten und ihrer Auswirkungen auf betroffene Geschäftsprozesse einschließlich tolerierbarer Unterbrechungszeiten einschließlich Auslösekriterien, Zuständigkeiten, Verfahren zur Umsetzung sowie regelmäßiger und anlassbezogener Erprobung und Aktualisierung verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass das KI-Produkt bei Fehlfunktionen schnell in einen sicheren Zustand überführt wird und wesentliche Funktionen geordnet abfallen oder wiederhergestellt werden. Dazu kann eine barrierearme Not-Aus-Funktion mit klarer Priorität über alle Steuerebenen entworfen werden; sichere Zustände und Verhalten sind zu definieren, z. B. definierte Abschaltungen oder herabgestufte Modi. Ergänzend dazu sind Tests und Validierungen über relevante Fehlerszenarien zweckmäßig, z. B. außerhalb des Einsatzbereichs. Darüber hinaus umfasst dies die Dokumentation von Notfallabläufen, Fallbackverhalten, Wiederherstellungsprozessen und -zeiten sowie eine begründete Sicherheitsargumentation. Hierzu könnten Abhängigkeiten von erforderlichen Komponenten und vorgelagerten Leistungen sowie die Auswirkungen ihrer Einschränkung oder ihres Wegfalls auf die Produktfunktionen bewertet und dokumentiert und darauf aufbauend technische Ausstiegs- und Kontinuitätsoptionen, etwa Ersatzkomponenten, alternative Dienste oder ein eingeschränkter Weiterbetrieb, einschließlich ihrer Voraussetzungen und Umsetzungsverfahren beschrieben werden.

**Betreiber:** Zweck der Anforderung ist es, dass im Betrieb sichere Abschaltung und Kontinuität gewährleistet werden. Dazu kann die Not-Aus-Funktion gut zugänglich konfiguriert und regelmäßig geübt werden; Betriebsgrenzen und Indikatoren für Verletzungen des Einsatzbereichs sind festzulegen und zu überwachen. Ergänzend dazu können Wiederherstellungsprozesse einschließlich definierter Wiederanlaufzeiten vorbereitet und im Zielumfeld verifiziert werden. Darüber hinaus sind klare Zuständigkeiten und Befugnisse für die Auslösung von Not-Aus, die Aktivierung von Fallback-Mechanismen und die Freigabe des Wiederanlaufs sinnvoll; Schulungen des Personals zu Notfall- und Rückfallprozeduren sowie die Protokollierung von Auslösungen und Tests können die Wirksamkeit nachweisen. Auf dieser Grundlage könnten die Auswirkungen auf betroffene Geschäftsprozesse und tolerierbare Unterbrechungszeiten bewertet, risikogerechte Ausstiegs- und Kontinuitätsmaßnahmen mit Auslösekriterien, Zuständigkeiten und Umsetzungsverfahren festgelegt sowie diese und die bestehenden Notfall- und Wiederherstellungsprozesse regelmäßig und anlassbezogen, etwa bei Änderungen relevanter Abhängigkeiten oder nach Vorfällen, erprobt und aktualisiert werden.

<!-- p. 57 -->

#### OPS.2.3 Incident-Management-Prozess verankern

**Kriterium:** Verantwortungsträger soll Incident-Management-Prozess bestehend aus dem Definieren von Vorfallstypen und Klassifizierung unter Berücksichtigung bestehender Definitionen des Qualitäts- und Risikomanagements, dem Festlegen von Rollen, Meldewegen und Eskalationspfaden, dem Erkennen, Klassifizieren und Dokumentieren von Vorfällen, dem Eindämmen und Überführen in einen sicheren Zustand, dem Benachrichtigen relevanter Stakeholder, dem Analysieren der Ursachen, sowie dem Umsetzen von Korrektur- und Wiederherstellungsmaßnahmen verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass das Incident-Management als geschlossener Regelkreis mit messbarer Wirksamkeit ausgestaltet ist und KI-spezifische Vorfallsarten gleichberechtigt neben klassischen IT-Sicherheitsvorfällen behandelt. Eine Anbindung an die bestehende Sicherheitsorganisation ist zweckmäßig, ergänzt um KI-spezifische Expertise für Phänomene wie Modellmanipulation, Prompt Injection oder Data Poisoning. Übungen, z. B. Tabletop-Exercises mit realistischen KI-Szenarien, sind erstrebenswert. Ergänzend dazu kann der Prozess so gestaltet werden, dass Erkenntnisse strukturiert in Entwicklungs-, Monitoringund Risikomanagementprozesse zurückfließen; Schnittstellen zu Sicherheitsvorfallmeldepflichten und zur Kommunikation mit Betreibern sind sinnvoll. Es können auch für externe Dritte, z. B.

Sicherheitsforschende, Kunden, Betreiber oder andere Akteure der Wertschöpfungskette, zugängliche Meldewege und Kontaktstellen für Hinweise auf vermutete Schwachstellen, Missbrauch oder Sicherheitsvorfälle bereitgestellt und bekannt gemacht werden. Eingehende Meldungen können mit Eingangszeitpunkt, Bewertung, Klassifizierung und Ergebnis nachvollziehbar dokumentiert sowie nach einheitlichen Maßstäben den einschlägigen Incident- oder Schwachstellenmanagementprozessen zugeführt werden.

**Betreiber:** Zweck der Anforderung ist es, dass Vorfälle im Einsatzkontext zuverlässig adressiert werden und KI-spezifische Aspekte angemessen mitbehandelt werden. Eine Integration in das bestehende Incident-Management der Organisation ist zweckmäßig, sodass keine isolierten KI-Sonderprozesse entstehen; KItypische Vorfallsarten wie Modellmissbrauch, Halluzinationen mit Folgewirkung oder Drift-getriebene Fehlentscheidungen können explizit verankert werden. Klare Schnittstellen zum Anbieter sind erstrebenswert, z. B. für Eskalation, Informationsaustausch und Bereitstellung von Modellupdates. Ergänzend dazu sind regelmäßige Übungen sowie eine Rückkopplung der Lessons Learned in Risikomanagement, Schulungen und Konfigurationsanpassungen sinnvoll. Es können außerdem zugängliche Meldewege und Kontaktstellen eingerichtet und bekannt gemacht werden, über die Nutzende, Kunden, betroffene Personen und weitere externe Dritte Hinweise auf vermutete Schwachstellen, Missbrauch oder Sicherheitsvorfälle übermitteln können. Eingehende Meldungen können mit Eingangszeitpunkt, Bewertung, Klassifizierung und Ergebnis nachvollziehbar dokumentiert und nach einheitlichen Maßstäben in das Incident-Management einbezogen sowie, soweit erforderlich, an den Anbieter weitergeleitet werden.

<!-- p. 58 -->

#### OPS.2.4 Incident-Management-Prozess für sicherheitsrelevante Ereignisse in der Lieferkette

**Kriterium:** Verantwortungsträger soll Incident-Management-Prozess für sicherheitsrelevante Ereignisse in der Lieferkette verankern.

**Abhängigkeit:** OPS.2.3

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass sicherheitsrelevante Ereignisse aus der Lieferkette spezifisch erkannt und behandelt werden, da diese außerhalb des direkten Einflussbereichs entstehen, sich aber unmittelbar auf das KI-System auswirken können. Dazu können lieferkettenbezogene Ereignistypen katalogisiert werden, z. B. kompromittierte Trainingsdatenquellen, manipulierte vortrainierte Modelle, verwundbare Bibliotheken in Modellpipelines oder Sicherheitsvorfälle bei Cloud- oder API-Anbietern. Ergänzend dazu sind

Untersuchungs- und Reaktionsverfahren zweckmäßig, die die Beteiligung vorgelagerter Lieferanten, vertragliche Meldepflichten und gemeinsame Forensik berücksichtigen. Darüber hinaus können Bezugsquellen für Threat Intelligence zu KI-Lieferketten und Software-Bill-of-Materials-Daten in die Erkennungslogik einbezogen werden.

**Betreiber:** Die Anforderung dient dazu, dass lieferkettenbezogene Sicherheitsereignisse, deren Ursprung beim Anbieter, bei Modell- oder Datenlieferanten liegt, im eigenen Einsatzkontext wirksam adressiert werden. Dazu können Meldungen vorgelagerter Anbieter zu Schwachstellen, Modellupdates oder Vorfällen strukturiert entgegengenommen und bewertet werden, z. B. zu kompromittierten Modellen oder betroffenen Trainingsdaten. Eskalationswege zu Lieferanten mit definierten Reaktionszeiten sind zweckmäßig. Ergänzend dazu ist eine Bewertung des Folge-Risikos für den eigenen Betrieb erstrebenswert, einschließlich vorbereiteter Maßnahmen wie temporäre Aussetzung der Nutzung, Wechsel auf ein Rückfallmodell oder zusätzliche Eingangs- und Ausgangsprüfungen.

<!-- p. 59 -->

### OPS.3 Iteration: Retraining & Updates

#### OPS.3.1 Qualitätsmaßanpassungsprozess verankern

**Kriterium:** Verantwortungsträger soll Qualitätsmaßanpassungsprozess bestehend aus der Festlegung geeigneter Qualitätsmaße und Angemessenheitskriterien, der nachvollziehbaren Herleitung einschließlich Annahmen, Datengrundlagen und Validierungsergebnissen, der Definition von Anpassungstriggern bei Änderungen von Anforderungen, Daten, Modellen oder Risiken, der formellen Freigabe und regelmäßigen Überprüfung sowie der Festlegung von Zuständigkeiten und revisionssicherer Dokumentation verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, dass ein belastbares und nachvollziehbares Vorgehen zur Festlegung und Anpassung geeigneter Qualitätsmaße etabliert wird, damit Performance und Risiken des KI-Systems über den Lebenszyklus konsistent bewertet werden können. Dazu kann der Prozess dokumentiert, formell freigegeben und regelmäßig überprüft werden; Kriterien für die Angemessenheit wie Use-Case-Relevanz, Risikoprofil, Metrikdefinition und Schwellenwerte können definiert werden. Vorgehen und Trigger zur Anpassung bei Änderungen von Anforderungen, Daten, Modellen oder Risiken können festgelegt werden. Die Herleitung inkl. Annahmen, Datengrundlagen und Validierungsergebnissen kann nachvollziehbar dokumentiert werden; Zuständigkeiten können bestimmt und Nachweise versioniert und revisionssicher aufbewahrt werden.

**Betreiber:** Ziel ist es, dass die vom Anbieter festgelegten Qualitätsmaße im eigenen Einsatzkontext wirksam angewendet und betriebliche Bewertungsprozesse daran ausgerichtet werden. Dazu kann die Übernahme der Anbieter-Qualitätsmaße in betriebliche Monitoring- und Reporting-Prozesse gehören; ergänzend können betriebsspezifische KPIs, z. B. Nutzerzufriedenheit, Prozessdurchlaufzeiten oder Eskalationshäufigkeit, für die eigene Steuerung definiert werden, ohne die Qualitätsmaße des KI-Systems selbst zu verändern. Messergebnisse können protokolliert, gegen die vom Anbieter vorgegebenen Schwellenwerte gespiegelt und in Management-Reviews einbezogen werden. Ergänzend dazu können Abweichungen gegenüber den Anbieter-Vorgaben dokumentiert und an den Anbieter gemeldet werden.

<!-- p. 60 -->

### OPS.4 Maintenance & Support

#### OPS.4.1 Beschwerde- und Feedbackprozess verankern

**Kriterium:** Verantwortungsträger soll Beschwerde- und Feedbackprozess zur Einreichung und Bearbeitung von Beschwerden einschließlich regelmäßiger Überprüfung von Nutzerfeedback und Bereitstellung von Informationen zum Einspruchsverfahren, Feedbackkanäle und Feedbackmechanismus, sowie Nutzung der Erkenntnisse für das Risiko- und Qualitätsmanagement verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, wirksame Beschwerdekanäle und verwertbare Nutzerrückmeldungen für Qualitätssicherung und Risikosteuerung zu ermöglichen. Dazu können barrierefreie Einreichungswege bereitgestellt werden, z. B. Formular, in der Anwendung oder per E-Mail; in der Benutzeroberfläche können klare Hinweise auf Feedback- oder Beschwerdeverfahren platziert werden. Kategorisierung, Fristen und Eskalation sind als Arbeitsablauf zweckmäßig; regelmäßige Auswertung und Dokumentation können die Nachvollziehbarkeit unterstützen. Ergänzend dazu können Form- und Ablauftests sowie Prüfungen der Nutzerfreundlichkeit und Barrierefreiheit erfolgen. Beschwerden können durch abrufbare Angaben zu Input, Output, Modellversion und Zeitstempel eindeutig der betroffenen Interaktion zugeordnet werden.

**Betreiber:** Ziel ist es, dass Nutzende Beschwerdewege kennen, nutzen können und Rückmeldungen erhalten. Dazu können Kanäle im Betrieb konfiguriert, Ansprechstellen und Service-Level definiert werden; ein Ticketsystem und Protokollierung können die Nachvollziehbarkeit fördern. Nutzende können über Beschwerdewege informiert werden, z. B. in häufigen Fragen, über den Support oder bei der Einarbeitung. Rückmeldungen können regelmäßig gesichtet, Trends und Risiken adressiert und relevante Punkte an den Anbieter zurückgespielt werden. Ergänzend dazu ist die Zugänglichkeit im konkreten Nutzungskontext zweckmäßig zu prüfen; Erkenntnisse zur Nutzerfreundlichkeit können in Verbesserungen der Prozesse und Texte einfließen. Bei der Beschwerdeerfassung können Input, Output, Modellversion und Zeitstempel der betroffenen Interaktion verknüpft und für die Bearbeitung abgerufen werden.

<!-- p. 61 -->

## 7 Retirement (RET)

Im Folgenden werden Maßnahmen aufgeführt, die einen geregelten Rahmen für die geordnete Außerbetriebnahme des KI-Systems schaffen sollen, indem sie die Bewertung von Abhängigkeiten und Auswirkungen sowie die geregelte Deaktivierung, Archivierung oder Löschung des Systems und seiner Daten verankern.

### RET.1 Decommissioning / Retirement

#### RET.1.1 End-of-Life-Prozess verankern

**Kriterium:** Verantwortungsträger soll End-of-Life-Prozess bestehend aus der Festlegung, Dokumentation und Umsetzung von Regelungen und Verfahren zur geplanten, ungeplanten oder fremdveranlassten Außerbetriebnahme, der Bewertung von Abhängigkeiten und Auswirkungen, der vorab vorzusehenden vertraglichen Mindestabsicherung gegenüber relevanten Vorlieferanten hinsichtlich Datenrückgabe, Artefaktexport, Löschnachweisen und Mindestvorlauffristen für Abkündigungen, der anwendungsfallspezifischen technischen Vorsorge, der Festlegung des Vorgehens bei fehlender Vorlaufzeit sowie der geordneten Deaktivierung, Archivierung oder Löschung des KI-Systems und seiner Daten verankern.

**Abhängigkeit:** Keine

**Hinweis zum Kriterium**

**Anbieter:** Ziel ist es, ein geordnetes Abschalten mit Transparenz und Nachvollziehbarkeit sicherzustellen. Dazu kann eine Deaktivierungsplanung für technische Komponenten einschließlich Rollen und Rechten sowie definierter Auslöser erfolgen; eine rechtzeitige, kanalgerechte Kommunikation an Betroffene, gegebenenfalls mit Ersatzlösung, ist zweckmäßig. Archivierung oder Verwerfen mit Begründung zu Modellparametern, Trainings- und Betriebsdaten, Nutzerkommunikation und Protokollen kann vorgesehen werden. Ergänzend dazu können Richtlinien und Verfahren konsistent dokumentiert und an die Qualitätsvorgaben für Betrieb und Sicherheit ausgerichtet werden. Bei der Außerbetriebnahme können fortwirkende Beschwerde- und Einspruchswege sowie die dafür erforderliche Archivierung relevanter Kommunikations- und Protokolldaten berücksichtigt werden. Für ungeplante oder fremdveranlasste Außerbetriebnahmen sind die vertragliche Mindestabsicherung und technische Vorsorge gegenüber relevanten Vorlieferanten anwendungsfallspezifisch auszugestalten sowie Maßnahmen bei fehlender Vorlaufzeit oder Mitwirkung des Vorlieferanten und zur unverzüglichen Information betroffener Betreiber vorzusehen, soweit rechtlich zulässig.

**Betreiber:** Ziel ist es, Betriebsunterbrechungen zu minimieren und Compliance im Übergang zu wahren. Dazu kann die Anbieterkommunikation frühzeitig für Übergangs- und Ersatzplanung genutzt werden, einschließlich Bewertung von Schnittstellen- und Datenabhängigkeiten; Deaktivierungsmaßnahmen können operativ flankiert werden, z. B. Berechtigungen sowie Änderungs- und Vorfallkoordination. Archivierung oder Löschung kann mit dem Anbieter abgestimmt und interne Aufbewahrungsfristen, vertragliche Pflichten und Protokolle können berücksichtigt werden. Ergänzend dazu ist es empfehlenswert, Geschäftskontinuitätsaspekte und Nutzerinformation im eigenen Kontext zu koordinieren. Beschwerde- und Einspruchswege können nach der Außerbetriebnahme im erforderlichen Umfang aufrechterhalten und die für ihre Bearbeitung benötigten Unterlagen nach den einschlägigen Aufbewahrungsvorgaben archiviert werden. Für ungeplante oder fremdveranlasste Außerbetriebnahmen sind die vertragliche Mindestabsicherung und technische Vorsorge gegenüber dem Anbieter anwendungsfallspezifisch auszugestalten sowie Maßnahmen zur Datensicherung und zur Fortführung, Einschränkung oder sicheren Einstellung betroffener Geschäftsprozesse auch ohne Vorlaufzeit oder Anbieterkommunikation vorzusehen.

<!-- p. 62 -->
