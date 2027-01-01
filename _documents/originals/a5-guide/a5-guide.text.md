[Original](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/KI/A5/A5_Leitfaden.pdf?__blob=publicationFile&v=3) · [PDF](a5-guide.original.pdf) · Markdown version made with pymupdf4llm 2.3, headings restored from the PDF outline, hyphenation repaired by a script. Cover, table of contents and running headers are omitted.

# A5-Leitfaden – Aufbau, Systematik und Anwendung der Prüfarchitektur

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

Die Prüfarchitektur „AI Audit and Assurance Assessment Architecture“ (A5) richtet sich an alle Akteure entlang der KI-Wertschöpfungskette, von Anbietern über Betreiber bis hin zu den mit Entwicklung, Betrieb und Aufsicht betrauten Einheiten. Das Ziel der A5 ist es, eine strukturierte Orientierung für die Entwicklung, Bereitstellung und den Betrieb fairer, sicherer und regelkonformer KI-Systeme zu bieten und damit einen belastbaren Beitrag zur Vertrauenswürdigkeit von KI über deren gesamten Lebenszyklus zu leisten.

### 1.2 Über diesen Leitfaden

Der vorliegende Leitfaden ergänzt die A5-Prüfarchitektur um erläuternde Hintergrundinformationen und definiert das aktuelle A5-Inventar. In Form von Fragen und Antworten erklärt er zentrale Begriffe, konzeptionelle Grundlagen und übergreifende Zusammenhänge. Dazu gehören beispielsweise das Zusammenspiel übergeordneter Prozesse und konkretisierender Anforderungen, die Bedeutung von Abhängigkeiten zwischen Kriterien sowie die Einordnung rollenbezogener Umsetzungshinweise. Ziel ist es, die Logik der Prüfarchitektur nachvollziehbar zu machen, Verständnisfragen zu klären und eine konsistente Anwendung zu unterstützen.

Der Leitfaden führt keine zusätzlichen Anforderungen ein und ersetzt weder die Kriterien noch die zugehörigen Hinweise der A5-Module. Vielmehr dient er als ergänzende Orientierung für alle, die A5 anwenden, umsetzen oder im Rahmen von Prüfungen heranziehen. Die Fragen und Antworten sind thematisch gegliedert und können sowohl zusammenhängend als auch gezielt zur Klärung einzelner Fragestellungen gelesen werden.

<!-- p. 5 -->

## 2 Fragen und Antworten zur A5

Die folgenden Fragen und Antworten sind nach Themenbereichen gegliedert und können unabhängig voneinander gelesen werden. Soweit eine Fragestellung weitere Themenbereiche oder besondere Regelungen einzelner A5-Dokumente berührt, wird auf die entsprechenden Zusammenhänge und Fundstellen verwiesen.

### 2.1 Einordnung und Aufbau

Die folgenden Antworten ordnen A5 gegenüber anderen Regelwerken ein und erläutern den modularen Aufbau der Prüfarchitektur. Sie zeigen, wie Kriterien, Profile und Profilmodule zusammenwirken und wie weitere Module ergänzt werden können.

#### 2.1.1 Wie grenzt sich A5 von der EU-KI-Verordnung und ISO/IEC 42001 ab?

Die A5 dient dazu, die Vertrauenswürdigkeit eines konkreten Bewertungsobjekts anhand der anwendbaren A5-Kriterien zu beurteilen. Das Bewertungsobjekt kann ein KI-System, aber auch ein Modell, ein Datensatz oder eine andere abgegrenzte Komponente sein. ISO/IEC 42001 stellt dagegen Anforderungen an ein KI-Managementsystem auf Organisationsebene. Die EU-KI-Verordnung legt rechtliche Pflichten fest, die insbesondere von der Rolle des Akteurs, der Art des KI-Systems und dessen Einsatzkontext abhängen.

Zwischen diesen Ansätzen bestehen inhaltliche Überschneidungen, etwa bei Risikomanagement, Dokumentation und organisatorischen Verantwortlichkeiten. Daraus folgt jedoch keine gegenseitige Anerkennung oder automatische Konformität. Eine A5-Prüfung ersetzt weder eine Zertifizierung nach ISO/IEC 42001 noch eine gegebenenfalls erforderliche Konformitätsbewertung nach der EU-KI-Verordnung. Umgekehrt belegen weder eine ISO/IEC-42001-Zertifizierung noch die Erfüllung der Anforderungen der EU-KI-Verordnung automatisch die Erfüllung der anwendbaren A5-Kriterien. Vorhandene Kontrollen und Nachweise können berücksichtigt werden; die eigenständige Beurteilung durch den A5-Prüfer bleibt erforderlich. Die Aussage der A5-Berichterstattung bezieht sich auf das abgegrenzte Bewertungsobjekt und die geprüften A5-Kriterien.

Auch die Verwendung der an der EU-KI-Verordnung orientierten Begriffe „Anbieter“ und „Betreiber“ begründet keine verbindliche rechtliche Einordnung. Die Rollenzuordnung und die daraus folgenden gesetzlichen Pflichten sind anhand der tatsächlichen Tätigkeiten und der einschlägigen Rechtsvorschriften zu bestimmen; eine A5-Prüfung ersetzt diese rechtliche Beurteilung nicht.

#### 2.1.2 Wie hängen A5-Kriterien, Profile und Profilmodule zusammen, und wie werden weitere Module ergänzt?

Die A5-Kriterien bilden die Gesamtmenge der Anforderungen für unterschiedliche Einsatzkontexte, Technologien und Betriebsmodelle von KI-Systemen oder deren Komponenten. Nicht alle Kriterien sind für jedes Bewertungsobjekt gleichermaßen relevant. Profile und Profilmodule strukturieren diese Gesamtmenge: Ein Profilmodul bündelt thematisch zusammengehörige Kriterien, während ein Profil die für eine A5-Prüfung maßgebliche Kriterienmenge festlegt.

Ein Profil kann einzelne A5-Kriterien, vollständige Profilmodule oder eine Kombination aus beidem enthalten. Für den Prüfer ist das vom Verantwortungsträger gewählte Profil maßgeblich. Die Bestimmung der für das konkrete Bewertungsobjekt anwendbaren Kriterien richtet sich nach der A5-Prüfmethodik. Profile und Profilmodule werden vom BSI zentral definiert, gepflegt, freigegeben und veröffentlicht; sie sind somit keine frei zusammenstellbare Kriterienauswahl.

Das derzeit vorliegende Horizontale Trustworthiness Basismodul bündelt grundlegende Anforderungen, die technologieübergreifend für unterschiedliche Arten von KI-Systemen angelegt sind. Es bildet eine gemeinsame Grundlage, erhebt jedoch nicht den Anspruch, die Besonderheiten jeder KI-Technologie im Detail abzudecken. Die vertiefenden technologiespezifischen Anforderungen sind Gegenstand ergänzender Module, die derzeit noch nicht veröffentlicht sind, sich aber in Arbeit befinden. Beispiele sind hier Module für LLM-basierte Agenten, Reinforcement Learning und generative KI. Das Cloudmodul adressiert ergänzend Besonderheiten von KI-Systemen, die in der Cloud betrieben werden. Die Module sind dabei nicht als sich gegenseitig ausschließende Alternativen zu verstehen. Ein Profil kann beispielsweise für ein cloudbasiertes generatives KI-System Kriterien des Basismoduls, des Cloudmoduls und eines künftig veröffentlichten technologiespezifischen Moduls zusammenführen. Die Module adressieren dabei unterschiedliche Aspekte desselben Bewertungsobjekts. Welche Kombination hier maßgeblich ist, ergibt sich aus dem vom BSI definierten und vom Verantwortungsträger gewählten Profil.

<!-- p. 6 -->

Die Architektur ist damit auf Erweiterbarkeit ausgelegt. Das BSI kann bestehende Profile und Profilmodule anpassen oder weitere veröffentlichen, ohne dass dafür die A5-Prüfmethodik selbst geändert werden muss. Die Veröffentlichung eines neuen Moduls bedeutet jedoch nicht, dass dessen Kriterien automatisch für jede A5-Prüfung anzuwenden sind. Maßgeblich bleiben das gewählte Profil und die Bestimmung der anwendbaren Kriterien nach der A5-Prüfmethodik.

#### 2.1.3 Wie sind A5-Kriterien strukturiert?

Die in einem Profil enthaltenen A5-Kriterien sind nach der vom BSI vorgegebenen Gruppierungsstruktur geordnet und gliedern sich in sechs Praktiken:

- Governance, Compliance & Scope (GCS)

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

<!-- p. 7 -->

**Hinweis zum Kriterium:** Nichtbindende Erläuterungen, die die Auslegung des Kriteriums unterstützen. Die Hinweise konkretisieren mögliche Umsetzungswege und Dokumentationsansätze, begründen jedoch keine eigenständigen Pflichten über den Kriterientext hinaus. Soweit die Hinweise nach Rollen differenzieren (Anbieter, Betreiber), dienen sie der Orientierung für die rollenspezifische Umsetzung.

### 2.2 Verständnis und Umsetzung der Kriterien

Dieser Abschnitt erläutert die Verbindlichkeit der Kriterien, ihre Abhängigkeiten und die Bedeutung der Anbieter- und Betreiberrolle. Außerdem wird erklärt, wie sich die Umsetzung am konkreten Bewertungsobjekt und dessen Einsatzkontext ausrichtet.

#### 2.2.1 Wie verbindlich sind die A5-Prüfmethodik und die Modalverben in den Kriterien?

Für eine A5-Prüfung sind die Vorgaben der A5-Prüfmethodik maßgeblich. Die Modalverben im jeweiligen Kriterientext bestimmen den Verbindlichkeitsgrad:

- MUSS: Die Anforderung ist zu erfüllen. Eine Nichterfüllung stellt eine Abweichung dar.

- SOLL: Die Anforderung ist im Regelfall zu erfüllen. Eine Nichtumsetzung ist in der Erklärung kontextbezogen und risikoangemessen zu begründen. Der Prüfer beurteilt diese Begründung. Fehlt sie oder ist sie nicht nachvollziehbar, liegt eine Abweichung vor.

- KANN: Die Umsetzung ist optional. Eine Nichtumsetzung stellt keine Abweichung dar.

Die ergänzenden Hinweise zu den Kriterien beschreiben unverbindliche Umsetzungswege und begründen keine zusätzlichen Anforderungen. Davon zu unterscheiden ist die durch die Hinweise ausgewiesene Rollenzuordnung: Sie bestimmt, für welche Rolle ein Kriterium umzusetzen ist (siehe Abschnitt 2.2.3).

#### 2.2.2 Was bedeuten „Parentprozesse“, „Childprozesse“ und die Abhängigkeiten zwischen A5-Kriterien?

Die Begriffe „Parentprozess“ und „Childprozess“ dienen der anschaulichen Beschreibung der Prozesslogik in A5. Als „Parentprozess“ wird ein übergreifender Prozess bezeichnet, dessen grundlegende Anforderungen durch abhängige Kriterien für bestimmte Aspekte konkretisiert werden. Diese Konkretisierungen werden als „Childprozesse“ bezeichnet, ohne dass damit eigenständige Prozesse gemeint sind. Die Begriffe begründen keine zusätzliche Systematik; maßgeblich sind die im Kriterienkatalog ausgewiesenen Anforderungen und Abhängigkeiten.

Beispielsweise beschreibt GCS.1.1 die grundlegenden Anforderungen und Verfahrensschritte des Risikomanagementprozesses. Die davon abhängigen Kriterien GCS.1.2 und GCS.1.3 greifen diesen Prozess auf und beziehen ihn auf Risiken einer mangelnden Rückverfolgbarkeit beziehungsweise mangelnden Erklärbarkeit des KI-Systems. Die Anforderungen des übergreifenden Prozesskriteriums und der jeweiligen Konkretisierung sind gemeinsam zu berücksichtigen. Die Logik besteht darin, diese Aspekte innerhalb des übergreifenden Risikomanagementprozesses zu behandeln, nicht darin, dessen Verfahrenslogik für jeden Aspekt gesondert aufzubauen.

Daneben enthält A5 eigenständige Kriterien ohne ausgewiesene Abhängigkeit. Diese sind anhand ihrer eigenen Anforderungen zu betrachten.

<!-- p. 8 -->

Diese Erläuterung beschreibt die Struktur der Kriterien und nimmt keine Bewertung der erforderlichen Nachweise vorweg. Welche Nachweise im konkreten Fall geeignet und ausreichend sind, beurteilt der A5-Prüfer auf Grundlage der A5-Prüfmethodik.

#### 2.2.3 Wie berücksichtigt A5 die Rollen Anbieter und Betreiber, und was gilt bei einer Doppelrolle?

Die Rollen Anbieter und Betreiber orientieren sich an den Begriffsbestimmungen der EU-KI-Verordnung. Sie schließen einander nicht aus: Eine Organisation kann beispielsweise ein KI-System selbst entwickeln oder entwickeln lassen, unter eigenem Namen in Betrieb nehmen und in eigener Verantwortung verwenden. In diesem Fall nimmt sie beide Rollen ein. Maßgeblich ist die tatsächliche Tätigkeit in Bezug auf das konkrete Bewertungsobjekt, nicht eine frei gewählte Rollenbezeichnung. Die Rolle ist entsprechend der A5-Prüfmethodik in der Systembeschreibung darzustellen und nachvollziehbar zu begründen.

Aus einer Doppelrolle folgt nicht, dass zwei getrennte Kontrollsysteme aufgebaut oder gleichartige Prozesse und Dokumentationen doppelt geführt werden müssen. Die Anforderungen, die sich aus beiden Rollen ergeben, können innerhalb eines gemeinsamen Kontrollsystems umgesetzt werden. Dabei dürfen rollenspezifische Verantwortlichkeiten und Aufgaben nicht verloren gehen. Gemeinsame Kontrollen können beide Rollen abdecken; soweit unterschiedliche Aufgaben bestehen, können ergänzende oder differenzierte Kontrollen erforderlich sein.

Die nach Anbieter und Betreiber getrennten Hinweise zu den A5-Kriterien kennzeichnen, für welche Rollen das jeweilige Kriterium umzusetzen ist. Enthält ein Kriterium ausschließlich Hinweise für Anbieter, müssen Organisationen, die für das konkrete Bewertungsobjekt ausschließlich die Betreiberrolle innehaben, dieses Kriterium nicht umsetzen; umgekehrt gilt Entsprechendes. Das Fehlen von Hinweisen für eine Rolle bildet somit die zugrunde gelegte Aufgabenverteilung ab und stellt keine redaktionelle Lücke dar.

Die inhaltlichen Umsetzungshinweise selbst sind nicht bindend. Sie beschreiben mögliche Umsetzungswege und begründen keine zusätzlichen Pflichten über den Kriterientext hinaus. Bei einer Doppelrolle sind die Hinweise nicht als zwei getrennte, vollständig abzuarbeitende Maßnahmenlisten zu verstehen, sondern als ergänzende Perspektiven auf dasselbe Kriterium.

Beim Kriterium zur internen KI-Policy kann beispielsweise eine gemeinsame Richtlinie sowohl Entwicklung und Bereitstellung als auch Betrieb und Nutzung von KI regeln. Sie kann eine einheitliche KI-Strategie und gemeinsame Nutzungsvorgaben enthalten und zugleich die Zuständigkeiten für Entwicklung, Freigabe, Betrieb, Überwachung und menschliche Aufsicht unterscheiden. Ein gemeinsamer Reviewprozess kann sowohl technische und regulatorische Änderungen als auch Erfahrungen und Vorfälle aus dem Betrieb aufgreifen. Zwei getrennte Richtlinien oder Reviewprozesse sind allein aufgrund der Doppelrolle nicht erforderlich. Erforderliche Funktionstrennungen bleiben davon unberührt.

In der Systembeschreibung ist nachvollziehbar darzustellen, wie die eingerichteten Kontrollen die anwendbaren Kriterien unter Berücksichtigung beider Rollen abdecken. Ob die konkrete Ausgestaltung angemessen ist und welche Nachweise hierfür geeignet und ausreichend sind, beurteilt der A5-Prüfer auf Grundlage der A5-Prüfmethodik.

#### 2.2.4 Müssen Prozesse und Kontrollen für jedes KI-System gleich umfangreich ausgestaltet sein?

Nein. A5 verlangt nicht, dass beispielsweise ein Betreiber eines internen RAG-Chatbots seine Prozesse und Kontrollen genauso ausgestaltet wie ein Anbieter, der eigene KI-Modelle entwickelt und bereitstellt. Entscheidend sind das konkrete Bewertungsobjekt, der Einsatzkontext, die Rolle des Verantwortungsträgers und die anwendbaren Kriterien. Soweit diese einen risikobasierten Ansatz verlangen, sind zudem die ermittelten Risiken maßgeblich. Ein vermeintlich einfacher Anwendungsfall ist allerdings nicht automatisch risikoarm.

<!-- p. 9 -->

Die Berücksichtigung dieser Unterschiede erfolgt auf mehreren Ebenen. Das gewählte Profil legt zunächst die maßgebliche Kriterienmenge fest. Einzelne Kriterien können unter den Voraussetzungen der A5-Prüfmethodik begründet als nicht anwendbar eingeordnet werden. Bei den anwendbaren Kriterien kann sich anschließend unterscheiden, wie umfangreich die Umsetzung ausfallen muss. Die rollenbezogenen Hinweise bieten hierfür Orientierung. Ein Kriterium darf jedoch nicht allein deshalb ausgeschlossen werden, weil seine Umsetzung aufwendig ist oder entsprechende Kontrollen bislang fehlen.

Beispielsweise kann eine Organisation mit wenigen KI-Anwendungen ihre Zuständigkeiten, Nutzungsvorgaben und regelmäßigen Überprüfungen in einer gemeinsamen KI-Richtlinie regeln. Bei einer Organisation mit zahlreichen unterschiedlichen KI-Systemen können dafür umfangreichere Regelungen und differenzierte Verfahren erforderlich sein. In beiden Fällen bleiben die Anforderungen des Kriteriums maßgeblich.

Auch die Dokumentation muss nicht für jedes Bewertungsobjekt denselben Umfang haben. Die Systembeschreibung muss die relevanten Eigenschaften und Kontrollen nachvollziehbar darstellen. Sie darf keine sachlich unzutreffenden Angaben enthalten. Unnötig kleinteilige Angaben sind nicht erforderlich. Welche Angaben erforderlich sind und wie detailliert sie ausfallen müssen, richtet sich nach den Vorgaben der A5-Prüfmethodik.

Unterschiedliche formale Assurance-Stufen sind damit nicht verbunden. A5-Prüfungen erfolgen stets mit hinreichender Sicherheit. Der Prüfer bestimmt die dafür erforderlichen Prüfungshandlungen unter Berücksichtigung des konkreten Bewertungsobjekts und beurteilt, welche Nachweise geeignet und ausreichend sind. Die Umsetzung kann somit unterschiedlich umfangreich sein; das geforderte Niveau der Prüfungssicherheit bleibt gleich.

#### 2.2.5 Wie sind Fachbegriffe wie Bias, Robustheit oder Datenqualität zu verstehen und praktisch anzuwenden?

Fachbegriffe wie Bias, Robustheit oder Datenqualität sind im Zusammenhang mit dem jeweiligen A5-Kriterium, dem konkreten Bewertungsobjekt und dessen Einsatzkontext zu verstehen. Maßgeblich sind die Begriffsbestimmungen und Anforderungen der A5-Dokumente. Für die fachliche Einordnung und die praktische Umsetzung können ergänzend einschlägige Veröffentlichungen des BSI herangezogen werden. Sie sind beispielsweise über die Themenseite „Künstliche Intelligenz“ und die Publikationssuche auf der Website des BSI zugänglich.

Die Publikationen erläutern etwa Grundlagen, beschreiben Risiken oder zeigen mögliche Vorgehensweisen und Maßnahmen auf. Je nach Fragestellung bieten beispielsweise folgende Veröffentlichungen Orientierung:

- Bias: Das Whitepaper Bias in der künstlichen Intelligenz erläutert unterschiedliche Bias-Arten entlang des KI-Lebenszyklus sowie Ansätze zu ihrer Erkennung und Reduzierung.

- Datenqualität: QUAIDAL bietet Orientierung zur Qualität von Daten und kann zur Konkretisierung datenbezogener Fragestellungen herangezogen werden.

- Reinforcement Learning: Das englischsprachige Whitepaper Reinforcement Learning Security in a Nutshell beschreibt Grundlagen, typische Angriffsvektoren und Schutzmaßnahmen.

- Sichere KI-Entwicklung: Die gemeinsam mit internationalen Partnerbehörden veröffentlichten Guidelines for Secure AI System Development bieten eine grundlegende Orientierung für die sichere Entwicklung und den Betrieb von KI-Systemen.

<!-- p. 10 -->

### 2.3 Prüfung und Nachweisführung

Die folgenden Antworten erläutern die Aussagekraft einer A5-Berichterstattung und ihre Abgrenzung zu Selbstauskünften und Zertifizierungen. Darüber hinaus wird beschrieben, unter welchen Voraussetzungen bestehende Dokumentationen, Nachweise und Kontrollen für eine A5-Prüfung genutzt werden können.

#### 2.3.1 Welche Aussagekraft hat ein A5-Testat gegenüber einer Selbstauskunft oder einer Zertifizierung?

Ein A5-Testat beruht auf einer unabhängigen Prüfung nach ISAE 3000 (Revised) oder einem entsprechenden nationalen Prüfungsstandard. Es erfolgt mit hinreichender Sicherheit und damit auf dem höheren der beiden in ISAE 3000 vorgesehenen Sicherheitsniveaus. Der Prüfer gewinnt durch eigene Prüfungshandlungen ausreichende und geeignete Nachweise für seine Schlussfolgerung. Die Aussagekraft beruht somit nicht allein auf den Angaben des Verantwortungsträgers, sondern auf deren unabhängiger Überprüfung.

Die A5-Prüfmethodik stellt hierfür Anforderungen an Unabhängigkeit, Berufsethik, Qualitätsmanagement und fachliche Qualifikation. Wirtschaftsprüfer unterliegen ergänzend ihren berufsrechtlichen Vorgaben. Andere Prüfer müssen die Einhaltung beruflicher Anforderungen oder gesetzlicher beziehungsweise regulatorischer Vorschriften nachweisen, die mindestens ebenso anspruchsvoll sind wie der IESBA Code und ISQM 1. Zusätzlich gelten die A5-spezifischen Anforderungen an die Qualifikation des Prüfungsteams. Eine fachliche Qualifikation allein genügt daher nicht. Soweit darüber hinaus technische Fachkompetenz erforderlich ist, kann der Prüfer Sachverständige hinzuziehen; die Verantwortung für die Schlussfolgerung verbleibt beim Prüfer.

Gegenüber einer reinen Selbstauskunft liegt der Mehrwert insbesondere in dieser unabhängigen Beurteilung und der nachvollziehbaren Darstellung ihrer Grundlagen. Die A5-Berichterstattung enthält neben der Schlussfolgerung die Systembeschreibung, die eingerichteten Kontrollen sowie Art und Umfang der Prüfungshandlungen und deren Ergebnisse. Festgestellte Abweichungen sind auch dann darzustellen, wenn sie nicht zu einer Änderung der Schlussfolgerung führen. Bei einer Berichterstattung vom Typ 2 wird zudem beurteilt, ob die Kontrollen während des angegebenen Zeitraums wirksam funktioniert haben. Folgeprüfungen sind nach der A5-Prüfmethodik als Typ 2 durchzuführen.

Gegenüber Zertifizierungen ist nach dem jeweiligen Gegenstand und Verfahren zu unterscheiden. Auch Zertifizierungen können auf unabhängigen Prüfungen und anspruchsvollen Qualitätsanforderungen beruhen. Eine Zertifizierung nach ISO/IEC 42001 betrifft beispielsweise das KI-Managementsystem einer Organisation. Die A5-Berichterstattung ermöglicht dagegen eine detaillierte Beurteilung der Kontrollen für ein konkret abgegrenztes Bewertungsobjekt anhand der anwendbaren A5-Kriterien. Ihr besonderer Nutzen liegt darin, dass die vorgesehenen Adressaten nicht nur eine zusammenfassende Bestätigung erhalten, sondern die geprüften Sachverhalte, Prüfungshandlungen und Ergebnisse für ihre eigene Risikobeurteilung nachvollziehen können.

Der Prüfer übernimmt die Verantwortung für seine Schlussfolgerung. Die anwendbaren Haftungsregelungen sind in der Berichterstattung offenzulegen; die Haftung richtet sich nach den gesetzlichen und vertraglichen Bestimmungen. Hinreichende Sicherheit bedeutet jedoch keine absolute Sicherheit. Eine A5-Berichterstattung ist weder eine Garantie für Fehlerfreiheit noch eine uneingeschränkte Zusicherung künftiger Vertrauenswürdigkeit. Ihre Aussage ist im Zusammenhang mit dem Prüfungsumfang, dem Stichtag beziehungsweise Zeitraum und den dargestellten Voraussetzungen und Einschränkungen zu lesen. Das BSI ist an der Prüfung und Berichterstattung nicht beteiligt.

<!-- p. 11 -->

#### 2.3.2 Können bestehende Dokumentationen, Nachweise und Kontrollen aus anderen Prüfungen oder Zertifizierungen für eine A5-Prüfung genutzt werden?

Bestehende Dokumentationen und Nachweise (Evidenzen), beispielsweise aus einer Zertifizierung nach ISO/IEC 42001 oder einer C5-Prüfung, können für die A5-Prüfung verwendet werden. Auch bereits eingerichtete Kontrollen können zur Erfüllung der A5-Kriterien beitragen. Unterlagen oder Kontrollen müssen nicht allein deshalb neu erstellt oder eingerichtet werden, weil sie ursprünglich einem anderen Prüfungs- oder Zertifizierungszweck dienten. Entscheidend ist, dass die vorhandenen Kontrollen und Nachweise die anwendbaren A5-Kriterien für das konkrete Bewertungsobjekt abdecken.

Die Kontrollen sind in der Systembeschreibung entsprechend den Anforderungen der A5-Prüfmethodik darzustellen. Der A5-Prüfer beurteilt, inwieweit die vorhandenen Nachweise für seine Prüfung geeignet und ausreichend sind. Dabei sind insbesondere der inhaltliche Bezug, der abgedeckte Zeitpunkt oder Zeitraum und die Aussagekraft der Nachweise relevant. Bei Bedarf sind ergänzende Nachweise oder Prüfungshandlungen erforderlich. Eine bestehende Zertifizierung oder ein anderer Prüfbericht führt somit nicht automatisch dazu, dass A5-Kriterien als erfüllt gelten. Der A5-Prüfer bleibt für seine eigenständige Schlussfolgerung auf Grundlage eigener Prüfungshandlungen verantwortlich.

Die besonderen Regelungen der A5-Prüfmethodik zu korrespondierenden Kontrollen und zur Berücksichtigung von Subdienstleistungsunternehmen bleiben unberührt.

#### 2.3.3 Wie ist die Nachweisführung bei unternehmensweiten Prozessen und deren Anwendung auf ein konkretes Bewertungsobjekt zu gestalten?

Die A5-Prüfung bezieht sich auf ein konkret abgegrenztes Bewertungsobjekt. Die dafür relevanten Prozesse und Kontrollen sind jedoch häufig nicht ausschließlich auf Ebene des jeweiligen Produkts oder Systems angesiedelt, sondern werden zentral für die gesamte Organisation definiert und umgesetzt. Dies kann beispielsweise übergreifende Prozesse zum Risikomanagement, zur Informationssicherheit oder zur KI-Governance betreffen. Die Prüfung eines einzelnen Bewertungsobjekts kann daher die Einbindung mehrerer Organisationseinheiten erfordern.

Für die Nachweisführung ist entscheidend, dass sowohl die Ausgestaltung des unternehmensweiten Prozesses als auch dessen Anwendung auf das konkrete Bewertungsobjekt nachvollziehbar sind. Eine allgemeine Prozessbeschreibung allein reicht hierfür nicht zwangsläufig aus. Ebenso können ausschließlich produktbezogene Nachweise unzureichend sein, wenn sie keinen Rückschluss auf die zugrunde liegenden übergreifenden Prozesse und Kontrollen ermöglichen.

Für die Nachvollziehbarkeit der Nachweisführung kann es hilfreich sein, zwischen folgenden Ebenen zu unterscheiden:

- **Unternehmensebene:** Welche übergreifenden Prozesse und Kontrollen bestehen und welche Organisationseinheiten sind für diese verantwortlich?

- **Anwendung auf das Bewertungsobjekt:** Wie werden die übergreifenden Prozesse und Kontrollen auf das konkrete Bewertungsobjekt angewendet und welche Zuständigkeiten bestehen hierfür?

- **Konkrete Nachweise:** Anhand welcher Unterlagen oder Aufzeichnungen lässt sich die tatsächliche Anwendung der Prozesse und Kontrollen auf das Bewertungsobjekt nachvollziehen?

Diese Unterscheidung dient lediglich der Orientierung und gibt keine bestimmte Dokumentationsstruktur vor.

Beispielsweise kann ein unternehmensweiter Risikomanagementprozess zentral durch eine Governance-Funktion verantwortet werden, während die Durchführung und Dokumentation der Risikobewertung für ein bestimmtes KI-System beim zuständigen Produktteam liegt. Für die Prüfung kann es daher erforderlich sein, sowohl die übergreifende Prozessbeschreibung als auch die produktspezifische Risikobewertung heranzuziehen und deren Zusammenhang nachzuvollziehen.

<!-- p. 12 -->

Da die erforderlichen Informationen und Nachweise auf unterschiedliche Organisationseinheiten verteilt sein können, ist es für die Vorbereitung und Durchführung der Prüfung hilfreich, die zuständigen Ansprechpartner und die Verantwortlichkeiten für unternehmensweite Prozesse sowie deren Anwendung auf das Bewertungsobjekt frühzeitig zu klären.

Eine gesonderte Dokumentation oder doppelte Nachweisführung ist hierfür nicht grundsätzlich erforderlich. Wie in Abschnitt 2.3.2 erläutert, können bestehende Unterlagen verwendet werden, sofern sie die anwendbaren A5-Kriterien abdecken und die Verbindung zwischen unternehmensweiten Prozessen und deren Anwendung auf das Bewertungsobjekt nachvollziehbar machen. Welche Nachweise im Einzelfall geeignet und ausreichend sind, beurteilt der A5-Prüfer auf Grundlage der A5-Prüfmethodik.

<!-- p. 13 -->

## 3 Aktuelles Inventar der A5-Prüfarchitektur

Das BSI erkennt die folgenden veröffentlichten Komponenten der A5-Prüfarchitektur als Bestandteil des offiziell unterstützten und aktuell operativ einsetzbaren A5-Inventars an.

### 3.1 Profilmodule

|Bezeichnung|Version|Veröffentlichung|
|---|---|---|
|Horizontales Trustworthiness Basismodul|1.0|11.12.2026|
|Betriebsmodul Cloud-Infrastruktur|1.0|11.12.2026|

### 3.2 Prüfmethodiken

|Bezeichnung|Version|Veröffentlichung|
|---|---|---|
|Prüfmethodik_nach_ISAE_3000|1.0|11.12.2026|

### 3.3 Profile

|Profilname|Version|Veröffentlichung|
|---|---|---|
|Basis-Vertrauenswürdigkeitsprofil|1.0|11.12.2026|
|_enthält Profilmodul_<br>Horizontales Trustworthiness Basismodul|1.0|11.12.2026|
|Beschreibung|||

Dieses Profil operationalisiert das Horizontale Trustworthiness Basismodul für die generische Prüfung von Bewertungsobjekten ohne spezifischen Anwendungs- oder Technologiekontext.

|Profilname||Version|Veröffentlichung|
|---|---|---|---|
|KI-Cloud-System-Profil||1.0|11.12.2026|
|_enthält Profilmodul_|Horizontales Trustworthiness Basismodul|1.0|11.12.2026|
|_enthält Profilmodul_|Betriebsmodul Cloud-Infrastruktur|1.0|11.12.2026|
|Beschreibung||||

Dieses Profil operationalisiert das Horizontale Trustworthiness Basismodul in Verbindung mit dem Betriebsmodul Cloud-Infrastruktur für die generische Prüfung von Bewertungsobjekten, die in Cloud-Betriebsumgebungen eingesetzt werden.

<!-- p. 14 -->

## 4 Begriffserläuterungen

- **A5**: Akronym für „AI Audit and Assurance Assessment Architecture“. Die modulare und zukunftssicher erweiterbare KI-Prüfarchitektur des BSI. A5 definiert Kriterien zur Beurteilung der Vertrauenswürdigkeit von KI-Systemen. Diese A5-Kriterien sind zukünftig Bestandteil der Standder-Technik-Bibliothek des BSI und können im Rahmen unterschiedlicher Prüfmethodiken verwendet werden, die unter dem Dach von A5 bereitgestellt werden.

- **A5-Kriterien**: Die zur Beurteilung der Vertrauenswürdigkeit eines Bewertungsobjekts anzuwendenden KI-spezifischen Kriterien. Jedes einzelne Kriterium formuliert eine prüfbare Aussage darüber, was der Verantwortungsträger in Bezug auf das Bewertungsobjekt umsetzen soll. Der Aufbau eines Kriteriums ist in Abschnitt 2.1.3 beschrieben.

- **A5-Prüfung**: Eine Prüfung der vom Verantwortungsträger erstellten Systembeschreibung und der darin beschriebenen Kontrollen in Bezug auf die anwendbaren A5-Kriterien, durchgeführt durch einen unabhängigen Prüfer in Form einer Prüfung mit hinreichender Sicherheit.

- **A5-Prüfmethodik**: Beschreibung der Methodik zur Bestimmung der anwendbaren A5-Kriterien und zur Durchführung von A5-Prüfungen.

- **Adressaten der A5-Berichterstattung**: Bestehende und potenzielle Nutzende des Bewertungsobjekts, deren unabhängige Prüfer, Dienstleister dieser Nutzenden sowie Aufsichts- und Regulierungsbehörden, an die sich die A5-Berichterstattung richtet. Die Adressaten verfügen über hinreichende Kenntnisse und ein hinreichendes Verständnis des Bewertungsobjekts, seiner Art und seines vorgesehenen Anwendungsfalls.

- **Anwendbare A5-Kriterien:** Diejenige Teilmenge der A5-Kriterien, die auf Grundlage des vom Verantwortungsträger gewählten Profils nach Maßgabe der A5-Prüfmethodik bestimmt wird und für das konkrete Bewertungsobjekt maßgeblich ist.

- **Bewertungsobjekt**: Das Bewertungsobjekt kann je nach Einzelfall ein vollständiges KI-System, eine Komponente hiervon, ein Datensatz, ein Modell oder ein sonstiger abgegrenzter Teil eines KI-Systems sein.

- **Beschreibung des Bewertungsobjekts**: Die vom Verantwortungsträger erstellte Beschreibung des Bewertungsobjekts, einschließlich seiner Identifikation, seines Umfangs und seiner Systemgrenzen, seines Betriebs- und Einsatzkontexts, seines Lebenszyklusbezugs, seiner Funktion sowie seiner KIspezifischen und datenbezogenen Eigenschaften. Die Beschreibung des Bewertungsobjekts ist Bestandteil der Systembeschreibung.

- **Nutzender**: Natürliche oder juristische Person, Behörde, Einrichtung oder sonstige Stelle, die das Bewertungsobjekt bestimmungsgemäß verwendet oder zu verwenden beabsichtigt. Der Begriff umfasst bestehende und potenzielle Nutzende einschließlich solcher, die mit dem Verantwortungsträger in einer vertraglichen Beziehung stehen. Der Begriff Nutzender ist vom Begriff des Betreibers zu unterscheiden: Ein Betreiber setzt das Bewertungsobjekt in eigener Verantwortung ein und kann selbst Verantwortungsträger sein; ein Nutzender verwendet das Bewertungsobjekt bestimmungsgemäß, ohne notwendigerweise die Verantwortung des Betreibers zu übernehmen.

- **Profil**: Eine definierte Auswahl, Kombination und Ausprägung von A5-Kriterien, welche die Grundmenge der anwendbaren A5-Kriterien für eine A5-Prüfung bestimmt. Diese Auswahl kann ausschließlich einzelne A5-Kriterien, ausschließlich Profilmodule oder eine Kombination aus beiden enthalten. Profile werden vom BSI zentral definiert, gepflegt, freigegeben und veröffentlicht. Der Verantwortungsträger wählt aus den veröffentlichten Profilen dasjenige, das sein Bewertungsobjekt sachgerecht abbildet. Für den Prüfer ist das vom Verantwortungsträger gewählte Profil maßgeblich.

<!-- p. 15 -->

- **Profilmodul**: Eine durch das BSI definierte Gruppierung von A5-Kriterien, die als Bestandteil eines Profils verwendet werden kann. Profilmodule können beispielsweise allgemeine Anforderungen, technologische Besonderheiten, Bereitstellungs- oder Betriebskontexte, regulatorische Anforderungen oder konkrete Anwendungsfälle adressieren.

- **Rolle**: Die Position, die der Verantwortungsträger in Bezug auf das Bewertungsobjekt innerhalb der KI-Wertschöpfungskette einnimmt. Der Verantwortungsträger kann die Rolle des Anbieters, des Betreibers, eine kombinierte Rolle (Anbieter und Betreiber zugleich) oder eine sonstige Rolle (z. B. Datenlieferant) einnehmen.

- **Systembeschreibung**: Sie umfasst die Beschreibung des Bewertungsobjekts sowie die für das Bewertungsobjekt eingerichteten Kontrollen.

- **Verantwortungsträger**: Die natürliche oder juristische Person, Behörde, Einrichtung oder sonstige Stelle, die für das Bewertungsobjekt verantwortlich ist und die Konformität mit den anwendbaren A5-Kriterien nachweisen will. Der Verantwortungsträger kann ein Anbieter, ein Betreiber oder eine sonstige verantwortliche Stelle sein. Er ist in der Systembeschreibung konkret zu benennen.
