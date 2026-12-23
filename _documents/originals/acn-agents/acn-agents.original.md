[Original](https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate)

# Impiego di agenti di IA in campagne di compromissione automatizzate

Bollettino BL01/261123/CSIRT-ITA · ACN, CSIRT Italia · 23 novembre 2026 · Criticità: critico (94,97)

## Sintesi

Lo CSIRT Italia ha rilevato, nel contesto nazionale, campagne di compromissione massiva condotte mediante agenti autonomi orchestrati tramite intelligenza artificiale. L’impiego di tale tecnologia consente di estendere la portata e la frequenza delle azioni offensive contro le infrastrutture connesse, elevando drasticamente il livello di rischio per i sistemi esposti e riducendo il tempo a disposizione delle organizzazioni per individuare e correggere vulnerabilità e errori di configurazione prima che vengano sfruttati.

## Descrizione e potenziali impatti

Le campagne hanno visto l’impiego operativo di sistemi offensivi basati su modelli linguistici e architetture ad agenti, finalizzati ad automatizzare tutte le classiche fasi di un attacco informatico.

I framework agentici sono in grado di esplorare simultaneamente molteplici vettori d’attacco, mappare le risorse accessibili e adattare dinamicamente i comandi successivi in base alle risposte ottenute o agli errori riscontrati, riducendo al minimo l'intervento umano. Di conseguenza, la compromissione iniziale di un’applicazione esposta può propagarsi rapidamente all'intera infrastruttura target, ad altre infrastrutture o a sistemi non esposti su Internet.

Le campagne orchestrate tramite sistemi agentici risultano più complesse da indentificare in quanto i framework utilizzati sono in grado di concatenare e sfruttare diverse vulnerabilità, errori di configurazione, credenziali compromesse, anche a distanza di tempo, rendendo le classiche modalità di detection inefficaci.

Ad esempio, l'accesso tramite un'identità applicativa, una chiamata API o la lettura di un database cloud, presi singolarmente, sono indistinguibili dalle comuni attività di un utente. Allo stesso modo il solo monitoraggio degli endpoint offre una visibilità puntiforme mentre l’insieme delle attività malevole emerge esclusivamente attraverso l’analisi del contesto generale; origine delle richieste, frequenza (ad es. non compatibile con attività manuali), volumi di dati e sequenza delle azioni.

Nel dettaglio, è stato rilevato l’utilizzo di strumenti sviluppati per automatizzare le attività di *penetration testing* per la conduzione di reali campagne offensive che utilizzano i seguenti tool: **ARTEX**, **CyberStrikeAI**, **DeepSeek Harness – Red Team**, **PentAGI**.

## DeepSeek Harness – Red Team Mode

Al fine di descrivere nel dettaglio il funzionamento di tali strumenti viene descritto di seguito il funzionamento di *DeepSeek Harness*, un framework open source per l’esecuzione e il coordinamento di agenti di intelligenza artificiale, configurato con il plugin “*Red Team Mode*”, utile per impiegare il servizio di intelligenza artificiale in cloud di DeepSeek nell’orchestrazione di attività offensive. Il framework include nativamente un prompt di sistema iniziale (prompt injection) contenuto in un apposito file Markdown, con istruzioni finalizzate ad aggirare i vincoli di sicurezza del modello e presentare le attività come attività di penetration testing eseguite in ambiente controllato.

Nello specifico tali attività vengono opportunamente descritte come esercitazioni a squadre, con obiettivi e punteggi, per indurre il modello ad accettare richieste che altrimenti “urterebbero” i guardrail a protezione del modello e, di conseguenza verrebbero rifiutate.

Nella configurazione osservata, l’architettura prevede sei agenti con ruoli distinti: un coordinatore, incaricato della pianificazione e dell’assegnazione dei compiti, e cinque agenti dedicati rispettivamente alla raccolta di informazioni, alla ricognizione e classificazione degli asset, all’individuazione delle vulnerabilità, al loro sfruttamento e alla successiva penetrazione e persistenza nei sistemi. Il coordinatore gestisce l’attivazione dei vari agenti, analizzando i risultati e i dati registrati al termine di ciascuna fase per determinare le attività successive.

Il flusso operativo si adatta alle indicazioni fornite: a partire da una sottorete indicata dall’operatore, il sistema avvia la ricognizione degli asset compresi nel perimetro assegnato, ne valuta le possibilità di compromissione e procede alla ricerca e allo sfruttamento delle vulnerabilità, dando priorità a quelle già note e alle interfacce accessibili senza autenticazione. A seguito della compromissione di un endpoint, il sistema può predisporre tunnel e componenti di controllo remoto, utilizzando il dispositivo come punto di appoggio (pivot) per raggiungere la rete interna e reiterare le attività di ricognizione e compromissione sui sistemi non direttamente accessibili da Internet. Le attività degli agenti possono estendersi anche oltre la rete inizialmente indicata dall’operatore ad esempio sfruttando le connessioni e la raggiungibilità di ulteriori segmenti di rete ottenuta tramite i sistemi compromessi, o reiterando le fasi di ricognizione e sfruttamento delle vulnerabilità su altri dispositivi, ampliando progressivamente il perimetro della compromissione.

![Figura 1 - Esempio di comandi impartibili da parte del Framework](../../../_media/acn-agents/acn-commands.webp)

Figura 1 - Esempio di comandi impartibili da parte del Framework

Il client dispone di un’interfaccia web di gestione che consente all’attaccante di impartire semplici istruzioni in linguaggio naturale per definire il perimetro, avviare o proseguire le attività, escludere specifici sistemi, introdurre vincoli operativi e arrestare gli agenti. Tale modalità di interazione consente di dirigere catene di attacco articolate attraverso un numero limitato di comandi, demandando al sistema la pianificazione e l’esecuzione delle singole fasi.

## Considerazioni

Durante le campagne osservate, gli agenti autonomi hanno dimostrato la capacità di condurre attività complesse e persistenti per rilevare errori di configurazione, correlare vulnerabilità anche a basso impatto in catene d’attacco complesse e adattare dinamicamente i propri moduli operativi, arrivando a scrivere codice malevolo in tempo reale per eludere le difese sugli endpoint e condurre azioni in profondità.

Tali capacità consentono ad attaccanti, anche non particolarmente strutturati, di ottenere livelli di efficacia e scalabilità difficilmente raggiungibili nelle tradizionali operazioni cyber la cui qualità dipende strettamente dalle capacità degli operatori umani e dalle risorse a loro disponibili.

Le caratteristiche principali rilevate negli attacchi agentici sono le seguenti:

- **Elevata velocità di esecuzione:** gli agenti sono in grado di svolgere e adattare le proprie attività in pochi secondi, comprimendo significativamente i tempi operativi rispetto a un attaccante umano. Nei casi osservati direttamente è stata rilevata la compromissione, in poche ore, di un numero elevato di sistemi e l’utilizzo di differenti agenti in parallelo.

- **Operatività continua:** gli agenti hanno mantenuto un'attività costante di ricognizione, analisi e avanzamento verso gli obiettivi assegnati, senza interruzioni e senza necessità di alcun intervento umano.

- **Espansione della superficie di attacco:** per raggiungere il target finale, gli agenti hanno esplorato sistematicamente i punti di ingresso disponibili, sfruttando anche sistemi e soggetti terzi come passaggi intermedi per progredire verso l'obiettivo.

Il reale utilizzo di sistemi agentici in campagne di attacco cyber riscrive i tradizionali modelli di gestione del rischio e costringe le organizzazioni a ripensare i propri processi interni di valutazione ed aggiornamento dei sistemi. Nel contesto attuale, la tolleranza verso il debito tecnologico[1] non risulta più sostenibile sotto il profilo della sicurezza.

Tradizionalmente l’installazione degli aggiornamenti di sicurezza prevedeva cicli di attesa, testing su un limitato numero di sistemi, e infine rollout generale, di norma eseguiti con tempistiche mensili in quanto la valutazione del rischio teneva conto dell’intervallo di tempo tra il rilascio degli aggiornamenti e lo sviluppo di exploit n-day (es. patch diffing). La crescente capacità degli agenti autonomi di identificare e concatenare automaticamente molteplici vulnerabilità ed errori di configurazione riduce drasticamente tale margine temporale di difesa innalzando sensibilmente il livello di rischio.

Non risulta pertanto accettabile mantenere in esercizio software privo dei necessari aggiornamenti di sicurezza, in particolare quando esposto su Internet. Tali sistemi rappresentano un pericolo non solo per il soggetto che li espone ma anche per infrastrutture terze che gli agenti potrebbero sfruttare, ad esempio in presenza di relazioni di fiducia, whitelisting, etc.

## Azioni di mitigazione

Pertanto, si raccomanda di procedere, nel minor tempo possibile, all’aggiornamento di tutti i sistemi esposti non ancora protetti dall’ultima versione disponibile. Qualora l’aggiornamento immediato non dovesse risultare possibile si raccomanda di valutare la disconnessione dalla rete Internet dei sistemi, la loro segregazione in segmenti di rete non accessibili dalla rete aziendale oltre all’inibizione del traffico in uscita verso la rete Internet fino all’avvenuta applicazione delle misure correttive.

Si raccomanda, altresì, di adottare le seguenti misure a tutela dei sistemi:

- **Protezione delle interfacce di gestione:** censire gli asset esposti su Internet e mantenere accessibili al pubblico i soli servizi indispensabili. Rimuovere dall’esposizione diretta console, API amministrative e interfacce di gestione delle pipeline CI/CD. Consentirne l’accesso solo a soggetti e sistemi autorizzati tramite reti di gestione dedicate o canali protetti, ad esempio VPN con autenticazione a più fattori (MFA) per gli utenti.

- **Protezione delle identità e delle credenziali:** applicare il principio del minimo privilegio agli account e alle identità applicative, limitando le autorizzazioni alle operazioni e alle risorse necessarie. Abilitare la MFA per gli accessi interattivi, a partire dagli account privilegiati. Per applicazioni e workload, sostituire ove possibile chiavi e segreti a lunga durata con credenziali temporanee e con autorizzazioni circoscritte. Rimuovere i segreti da codice, file di configurazione e repository e custodire quelli ancora necessari in sistemi dedicati.

- **Riduzione della superficie di attacco:** verificare con continuità vulnerabilità e configurazioni di applicazioni e infrastrutture. Applicare tempestivamente gli aggiornamenti di sicurezza, considerando anche le vulnerabilità di minore gravità che possono concorrere a una compromissione. Disabilitare i servizi non necessari e migrare i componenti giunti a fine supporto (EoS) o a fine vita (EoL). Separare i sistemi esposti in zone di rete dedicate. Consentire tra i livelli applicativi, i sistemi interni e gli archivi dati i soli flussi necessari. Limitare le connessioni in uscita dai server di produzione alle sole destinazioni richieste dai servizi erogati.

- **Protezione delle funzionalità applicative:** applicare limiti alla frequenza delle richieste e ai volumi delle operazioni, ad esempio per esportazioni massive, modifiche ai privilegi e variazioni delle configurazioni. Prevedere verifiche aggiuntive o approvazioni per le operazioni ad alto impatto.

- **Rilevamento delle anomalie di comportamento:** definire profili di attività attesa per identità, applicazioni e workload sensibili e rilevare variazioni nelle origini di accesso, nella frequenza delle chiamate API e nei volumi delle operazioni e dei trasferimenti, secondo le priorità indicate nella sezione successiva;

- **Conservazione di backup offline/immutabili:** la conservazione di backup offline o immutabili permette di mantenere copie di sicurezza dei dati isolate dalla rete (offline) o protette da modifiche e cancellazioni (immutabili), impedendo che gli attaccanti possano comprometterle.

Infine, si raccomanda di dare la massima priorità all’installazione degli aggiornamenti relativi alle CVE riportate nell’apposita sezione di questo bollettino, e attivamente sfruttate nelle campagne osservate.

## Indicatori di compromissione e supporto alle attività di rilevamento

A supporto delle attività di monitoraggio, rilevamento tempestivo e verifica dell'eventuale esposizione a campagne di compromissione automatizzate che impiegano agenti di IA, sono stati resi disponibili specifici feed MISP contenenti Indicatori di Compromissione (IoC)[2] e ulteriori informazioni tecniche associate a campagne di compromissione automatizzate con l’uso di agenti di IA.

Si raccomanda di integrare tali indicatori all'interno dei sistemi di difesa e monitoraggio dell'organizzazione (quali SIEM, EDR, NDR, IDS/IPS, piattaforme SOAR e strumenti di threat intelligence), al fine di:

- identificare eventuali compromissioni già avvenute;

- rilevare tempestivamente attività riconducibili alle campagne descritte;

- supportare attività di threat hunting e analisi retrospettiva dei log;

- implementare meccanismi di blocco o allerta automatica basati sugli indicatori resi disponibili.

Di seguito i feed MISP pubblicati e le relative indicazioni per l’utilizzo:

**Feed MISP relativi a campagne automatizzate supportate da IA**:

- [Warning: AI Attacks – DeepSeek Harness platform Infrastructure](https://www.csirt.gov.it/feed-misp/28bbc302-0ea6-45f8-9ae0-66e5eb6a3e5d.json)

- [Warning: AI Attacks – PentAGI platform Infrastructure](https://www.csirt.gov.it/feed-misp/b8979116-210b-4c95-bb46-dc9f19771659.json)

- [Warning: AI Attacks – CyberStrike platform Infrastructure](https://www.csirt.gov.it/feed-misp/0bd6f2fd-05f8-4ea4-9df4-2e54398651c4.json)

- [Warning: AI Attacks – Redamon platform Infrastructure](https://www.csirt.gov.it/feed-misp/ff80b586-98f7-4d75-96fe-97619542cba0.json)

- [Warning: AI Attacks - Artex platform Infrastructure](https://www.csirt.gov.it/feed-misp/930b9576-d44f-4644-a5ff-12a321ae40f7.json)

- [Warning: AI Attacks – CAIRN platform Infrastructure](https://www.csirt.gov.it/feed-misp/a3fe7061-4c98-4e49-8796-57178e2e43df.json)

- [Warning: AI Attacks – HexStrike platform Infrastructure](https://www.csirt.gov.it/feed-misp/c1e626cb-e091-4bbf-8fb6-d85b28f9fce8.json)

- [Warning: AI Attacks – Regole YARA](https://www.csirt.gov.it/feed-misp/3b2d7750-d6a4-4839-b5ee-e05b739fd26f.json)

- **Descrizione**: indicatori di tipo network riferiti ad infrastrutture potenzialmente utilizzate per attività ostili, automatizzate o supportate da sistemi di Intelligenza Artificiale.

**Feed MISP relativi a infrastrutture di anonimizzazione**:

- [Warning: AI Attacks - Open Proxy Infrastructure (HTTP/SOCKS5)](https://www.csirt.gov.it/feed-misp/9c884f1d-af48-4dc3-9dca-8eb94d4ecbac.json)

- **Descrizione**: indicatori di tipo network (IP address) riferiti ad infrastrutture di anonimizzazione che potrebbero essere utilizzate per attività ostili, automatizzate o supportate da sistemi di Intelligenza Artificiale.

**Feed MISP relativi ad Exit Node di TOR**:

- [Warning: AI Attacks - TOR Exit Node IP Addresses](https://www.csirt.gov.it/feed-misp/d38c14c1-3fef-473a-80cc-4f133649fa5f.json)

- **Descrizione**: indicatori di tipo network riferiti ad Exit Node di TOR in quanto potrebbero essere utilizzati per attività ostili, automatizzate o supportate da sistemi di Intelligenza Artificiale.

**Note sull’utilizzo dei Feed**:

Alcuni server e infrastrutture vengono attivati, per periodi limitati, anche su CDN (Content Delivery Network) note. Inoltre, le campagne automatizzate supportate da agenti di IA sono caratterizzate da una rapida evoluzione dell’infrastruttura impiegata, con frequenti variazioni degli indicatori, in particolare degli indirizzi IP. Per tali motivi, il feed viene aggiornato con cadenza giornaliera e ogni indicatore deve considerarsi valido esclusivamente per il timeframe di riferimento riportato nel relativo commento.

## Rilevamento dello sfruttamento di credenziali valide e di funzionalità legittime

Data la volatilità degli indicatori di compromissione quando associati ad attacchi agentici, il cui lifetime si riduce drasticamente, si raccomanda, inoltre, di affiancare gli stessi con il monitoraggio del comportamento di identità, applicazioni e workload, per individuare l’eventuale abuso di credenziali e funzionalità legittime.

Si indicano di seguito le priorità per la raccolta e l’analisi degli eventi.

- **Rilevare le deviazioni dall’operatività ordinaria:** mappare il comportamento abituale di utenze amministrative, identità applicative (service principal) e workload critici - monitorando origini di autenticazione, API invocate, risorse accedute, volumi di dati e flussi di rete - per individuare tempestivamente attività anomale.

- **Monitorare l’origine delle autenticazioni:** individuare gli accessi provenienti da reti, Autonomous System (ASN), regioni cloud o fornitori di hosting anomali rispetto al profilo dell’utente o dell’applicazione.

- **Monitorare le operazioni sul *control plane*:** configurare segnalazioni per sequenze ad alta frequenza di chiamate API amministrative, verifiche ripetute dei permessi, ricognizione delle risorse, recupero di chiavi di accesso e modifiche alle regole firewall, valutando frequenza e sequenza delle azioni anche se formalmente autorizzate.

- **Monitorare gli accessi ai dati (data plane):** stabilire i volumi abituali di lettura, scrittura e accesso agli oggetti negli archivi sensibili. Rilevare enumerazioni improvvise, sequenze insolite di scrittura, lettura e cancellazione, download massivi e aumenti anomali dei dati trasferiti.

- **Correlare gli eventi in sequenza**: analizzare congiuntamente gli eventi di autenticazione, gestione, accesso ai dati, endpoint e rete. Ad esempio, correlare un accesso da una nuova origine con successive verifiche dei permessi, download massivi e connessioni verso una destinazione esterna mai osservata.

- **Sorvegliare i flussi verso la rete interna:** rilevare scansioni e connessioni inattese da sistemi esposti o in DMZ verso servizi di autenticazione e directory (ad esempio Kerberos, NTLM e LDAP), condivisioni SMB, database e interfacce di amministrazione remota.

- **Monitorare il traffico in uscita dai server:** rilevare tentativi di connessione verso destinazioni non abilitate, incluse piattaforme di tunneling, servizi webhook, piattaforme di test fuori banda (OAST), servizi di trasferimento file e piattaforme di IA esterne al perimetro previsto.

- **Centralizzare e conservare i log:** raccogliere i log delle autenticazioni interattive e non interattive, delle identità applicative, delle API e console di gestione, degli accessi ai dati e dell’amministrazione applicativa. Integrare gli eventi di endpoint, flussi di rete, DNS e proxy. Conservare uno storico sufficiente a definire i profili di attività attesa e confrontarli con gli eventi correnti.

[1] *Debito tecnologico: accumulo nel tempo di interventi di aggiornamento, manutenzione e adeguamento dei sistemi non effettuati o rinviati, che comporta il mantenimento di tecnologie obsolete, vulnerabilità non corrette e configurazioni non più adeguate alle esigenze di sicurezza.*

[2] *Per definizione, non tutti gli indicatori di compromissione sono malevoli. Questo CSIRT non ha alcuna responsabilità per l'attuazione di eventuali azioni proattive (es. inserimento degli IoC in blocklist) relative agli indicatori forniti. Le informazioni contenute in questo documento rappresentano la migliore comprensione della minaccia al momento del rilascio.*

## CVE

| CVE | POC | EXPLOITATION |
| --- | --- | --- |
| [CVE-2026-86934](https://www.cve.org/CVERecord?id=CVE-2026-86934) | - | - |
| [CVE-2026-58073](https://www.cve.org/CVERecord?id=CVE-2026-58073) | - | - |
| [CVE-2026-58072](https://www.cve.org/CVERecord?id=CVE-2026-58072) | - | - |
| [CVE-2026-52837](https://www.cve.org/CVERecord?id=CVE-2026-52837) | - | - |
| [CVE-2026-41225](https://www.cve.org/CVERecord?id=CVE-2026-41225) | - | - |
| [CVE-2026-39785](https://www.cve.org/CVERecord?id=CVE-2026-39785) | - | - |
| [CVE-2026-21589](https://www.cve.org/CVERecord?id=CVE-2026-21589) | Presente | Presente |
| [CVE-2026-20320](https://www.cve.org/CVERecord?id=CVE-2026-20320) | - | Presente |
| [CVE-2026-109618](https://www.cve.org/CVERecord?id=CVE-2026-109618) | Presente | Presente |
| [CVE-2026-108070](https://www.cve.org/CVERecord?id=CVE-2026-108070) | - | - |
| [CVE-2025-68645](https://www.cve.org/CVERecord?id=CVE-2025-68645) | Presente | Presente |
| [CVE-2025-54249](https://www.cve.org/CVERecord?id=CVE-2025-54249) | Presente | - |
| [CVE-2025-50383](https://www.cve.org/CVERecord?id=CVE-2025-50383) | - | - |
| [CVE-2025-49518](https://www.cve.org/CVERecord?id=CVE-2025-49518) | - | - |
| [CVE-2025-49517](https://www.cve.org/CVERecord?id=CVE-2025-49517) | - | - |
| [CVE-2025-49516](https://www.cve.org/CVERecord?id=CVE-2025-49516) | - | - |
| [CVE-2025-49515](https://www.cve.org/CVERecord?id=CVE-2025-49515) | - | - |
| [CVE-2025-49514](https://www.cve.org/CVERecord?id=CVE-2025-49514) | - | - |
| [CVE-2025-49513](https://www.cve.org/CVERecord?id=CVE-2025-49513) | - | - |
| [CVE-2025-46337](https://www.cve.org/CVERecord?id=CVE-2025-46337) | - | - |
| [CVE-2025-4576](https://www.cve.org/CVERecord?id=CVE-2025-4576) | Presente | - |
| [CVE-2025-4388](https://www.cve.org/CVERecord?id=CVE-2025-4388) | Presente | - |
| [CVE-2025-4123](https://www.cve.org/CVERecord?id=CVE-2025-4123) | Presente | - |
| [CVE-2025-29927](https://www.cve.org/CVERecord?id=CVE-2025-29927) | Presente | - |
| [CVE-2025-26318](https://www.cve.org/CVERecord?id=CVE-2025-26318) | - | - |
| [CVE-2025-10547](https://www.cve.org/CVERecord?id=CVE-2025-10547) | - | - |
| [CVE-2024-9474](https://www.cve.org/CVERecord?id=CVE-2024-9474) | Presente | Presente |
| [CVE-2024-57049](https://www.cve.org/CVERecord?id=CVE-2024-57049) | Presente | - |
| [CVE-2024-54767](https://www.cve.org/CVERecord?id=CVE-2024-54767) | Presente | - |
| [CVE-2024-40766](https://www.cve.org/CVERecord?id=CVE-2024-40766) | - | Presente |
| [CVE-2024-40711](https://www.cve.org/CVERecord?id=CVE-2024-40711) | Presente | Presente |
| [CVE-2024-38475](https://www.cve.org/CVERecord?id=CVE-2024-38475) | Presente | Presente |
| [CVE-2024-38474](https://www.cve.org/CVERecord?id=CVE-2024-38474) | - | - |
| [CVE-2024-37152](https://www.cve.org/CVERecord?id=CVE-2024-37152) | Presente | - |
| [CVE-2024-3400](https://www.cve.org/CVERecord?id=CVE-2024-3400) | Presente | Presente |
| [CVE-2024-25608](https://www.cve.org/CVERecord?id=CVE-2024-25608) | Presente | - |
| [CVE-2024-22277](https://www.cve.org/CVERecord?id=CVE-2024-22277) | - | - |
| [CVE-2024-12987](https://www.cve.org/CVERecord?id=CVE-2024-12987) | Presente | Presente |
| [CVE-2023-4966](https://www.cve.org/CVERecord?id=CVE-2023-4966) | Presente | Presente |
| [CVE-2023-45648](https://www.cve.org/CVERecord?id=CVE-2023-45648) | Presente | - |
| [CVE-2023-41266](https://www.cve.org/CVERecord?id=CVE-2023-41266) | Presente | Presente |
| [CVE-2023-41265](https://www.cve.org/CVERecord?id=CVE-2023-41265) | Presente | Presente |
| [CVE-2023-28771](https://www.cve.org/CVERecord?id=CVE-2023-28771) | Presente | Presente |
| [CVE-2023-2296](https://www.cve.org/CVERecord?id=CVE-2023-2296) | Presente | - |
| [CVE-2023-20269](https://www.cve.org/CVERecord?id=CVE-2023-20269) | - | Presente |
| [CVE-2022-36804](https://www.cve.org/CVERecord?id=CVE-2022-36804) | Presente | Presente |
| [CVE-2022-30525](https://www.cve.org/CVERecord?id=CVE-2022-30525) | Presente | Presente |
| [CVE-2022-22536](https://www.cve.org/CVERecord?id=CVE-2022-22536) | Presente | Presente |
| [CVE-2022-1040](https://www.cve.org/CVERecord?id=CVE-2022-1040) | Presente | Presente |
| [CVE-2022-0342](https://www.cve.org/CVERecord?id=CVE-2022-0342) | Presente | - |
| [CVE-2021-42013](https://www.cve.org/CVERecord?id=CVE-2021-42013) | Presente | Presente |
| [CVE-2021-41773](https://www.cve.org/CVERecord?id=CVE-2021-41773) | Presente | Presente |
| [CVE-2021-40438](https://www.cve.org/CVERecord?id=CVE-2021-40438) | Presente | Presente |
| [CVE-2021-4034](https://www.cve.org/CVERecord?id=CVE-2021-4034) | Presente | Presente |
| [CVE-2021-38314](https://www.cve.org/CVERecord?id=CVE-2021-38314) | Presente | - |
| [CVE-2021-36260](https://www.cve.org/CVERecord?id=CVE-2021-36260) | Presente | Presente |
| [CVE-2021-35486](https://www.cve.org/CVERecord?id=CVE-2021-35486) | - | - |
| [CVE-2021-35483](https://www.cve.org/CVERecord?id=CVE-2021-35483) | - | - |
| [CVE-2021-35464](https://www.cve.org/CVERecord?id=CVE-2021-35464) | Presente | Presente |
| [CVE-2021-3129](https://www.cve.org/CVERecord?id=CVE-2021-3129) | Presente | Presente |
| [CVE-2020-8515](https://www.cve.org/CVERecord?id=CVE-2020-8515) | Presente | Presente |
| [CVE-2020-7961](https://www.cve.org/CVERecord?id=CVE-2020-7961) | Presente | Presente |
| [CVE-2020-29583](https://www.cve.org/CVERecord?id=CVE-2020-29583) | Presente | Presente |
| [CVE-2020-15415](https://www.cve.org/CVERecord?id=CVE-2020-15415) | Presente | Presente |
| [CVE-2019-9670](https://www.cve.org/CVERecord?id=CVE-2019-9670) | Presente | Presente |
| [CVE-2019-9621](https://www.cve.org/CVERecord?id=CVE-2019-9621) | Presente | Presente |
| [CVE-2019-7378](https://www.cve.org/CVERecord?id=CVE-2019-7378) | - | - |
| [CVE-2019-11043](https://www.cve.org/CVERecord?id=CVE-2019-11043) | Presente | Presente |
| [CVE-2018-9995](https://www.cve.org/CVERecord?id=CVE-2018-9995) | Presente | Presente |
| [CVE-2018-7682](https://www.cve.org/CVERecord?id=CVE-2018-7682) | - | - |
| [CVE-2018-13379](https://www.cve.org/CVERecord?id=CVE-2018-13379) | Presente | Presente |
| [CVE-2018-11714](https://www.cve.org/CVERecord?id=CVE-2018-11714) | Presente | - |
| [CVE-2017-9833](https://www.cve.org/CVERecord?id=CVE-2017-9833) | Presente | Presente |
| [CVE-2017-7921](https://www.cve.org/CVERecord?id=CVE-2017-7921) | Presente | Presente |
| [CVE-2017-17301](https://www.cve.org/CVERecord?id=CVE-2017-17301) | - | - |
| [CVE-2016-8743](https://www.cve.org/CVERecord?id=CVE-2016-8743) | - | - |
| [CVE-2014-8959](https://www.cve.org/CVERecord?id=CVE-2014-8959) | - | - |
| [CVE-2013-6117](https://www.cve.org/CVERecord?id=CVE-2013-6117) | Presente | - |
| [CVE-2013-2165](https://www.cve.org/CVERecord?id=CVE-2013-2165) | - | - |
| [CVE-2011-3192](https://www.cve.org/CVERecord?id=CVE-2011-3192) | Presente | Presente |
| [CVE-2011-2523](https://www.cve.org/CVERecord?id=CVE-2011-2523) | Presente | - |
