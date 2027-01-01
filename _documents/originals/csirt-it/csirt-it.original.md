# Agenti di IA: potenziali rischi per gli ambienti di sviluppo software e l’integrità del codice sorgente

CSIRT Italia, Agenzia per la cybersicurezza nazionale. Bollettino BL01/261217/CSIRT-ITA, 17 dicembre 2026. Criticità: Alto (77.91).

## Sintesi

In continuità con quanto già rappresentato nel bollettino [BL01/261123/CSIRT-ITA](https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate), lo CSIRT Italia ha rilevato ulteriori scenari di compromissione nell’ambito dei quali l’impiego di sistemi agentici e modelli linguistici può incrementare le capacità operative degli attori malevoli.

In particolare, assumono rilevanza le attività rivolte agli ambienti di sviluppo software, caratterizzate dalla sottrazione di token di autenticazione del personale tecnico, dall’esfiltrazione di codice sorgente e dall’alterazione non autorizzata dei repository. In tale contesto, l’automazione basata su IA può accelerare la ricognizione e l’analisi del codice, amplificando i potenziali impatti lungo la *software supply chain*.

## Descrizione e potenziali impatti

Le attività recentemente analizzate evidenziano uno scenario di compromissione delle infrastrutture per la gestione delle versioni del codice sorgente e lo sviluppo software (es. GitHub), nell’ambito del quale il ricorso a modelli linguistici e architetture ad agenti può contribuire ad accelerare e automatizzare le operazioni condotte dagli attori malevoli.

In tale scenario assumono particolare rilevanza le tecniche di compromissione e i relativi potenziali impatti descritti di seguito.

- **Acquisizione e abuso di token di autenticazione:** sottrazione e utilizzo non autorizzato di token validi, impiegati dal personale tecnico e dagli sviluppatori per l’accesso alle piattaforme di gestione delle versioni del codice sorgente tramite API e strumenti di sviluppo. A differenza delle ordinarie credenziali basate su utente e password, il riutilizzo di tali token può consentire agli attori malevoli di operare nell’ambito delle autorizzazioni a essi associate, senza che sia necessariamente richiesta una nuova verifica mediante autenticazione a più fattori (MFA).

- **Ricognizione e analisi automatizzata dei repository:** l’impiego di modelli linguistici può agevolare l’esplorazione, la classificazione e l’analisi di repository di codice sorgente complessi, accelerando l’individuazione di segreti, credenziali, file di configurazione e componenti applicativi critici.

- **Esfiltrazione e alterazione del codice sorgente**: copia e modifica non autorizzate del codice presente nei repository compromessi, con impatti sulla riservatezza del patrimonio informativo e sull’integrità degli asset software delle organizzazioni coinvolte.

- **Potenziale propagazione lungo la *software supply chain***: le modifiche non autorizzate apportate al codice sorgente possono propagarsi attraverso le pipeline di integrazione e distribuzione continua (CI/CD), con il rischio che codice malevolo venga integrato nel software destinato agli ambienti di produzione o distribuiti a soggetti terzi.

## Considerazioni

L’impiego di sistemi agentici a supporto della compromissione degli ambienti di sviluppo può incrementare la rapidità e la scalabilità delle operazioni offensive, comprimendo i margini temporali a disposizione delle organizzazioni per il rilevamento e il contenimento dell’incidente.

L’utilizzo di token di autenticazione validi può rendere le attività malevole difficilmente distinguibili dalle ordinarie operazioni del personale tecnico. In tale scenario, i controlli puntuali risultano spesso insufficienti e l’individuazione delle anomalie richiede un’analisi correlata del contesto operativo attraverso i log applicativi e di audit.

La compromissione dei repository di un fornitore software può inoltre generare rischi sull’integrità degli artefatti distribuiti anche in assenza di accessi diretti ai sistemi degli utilizzatori finali, estendendo il perimetro di esposizione lungo la catena di approvvigionamento.

## Azioni di mitigazione

A integrazione delle misure già rappresentate nel bollettino [BL01/261123/CSIRT-ITA](https://www.acn.gov.it/portale/w/impiego-di-agenti-di-ia-in-campagne-di-compromissione-automatizzate), si raccomanda alle organizzazioni di adottare i seguenti accorgimenti specifici per gli ambienti di sviluppo software e la gestione delle dipendenze:

- **Gestione del ciclo di vita dei token di sviluppo:** limitare l’impiego di token a lunga durata per l’accesso alle piattaforme di gestione delle versioni del codice, privilegiando credenziali temporanee con autorizzazioni circoscritte ai singoli repository. Predisporre procedure rapide per la revoca dei token e l’invalidazione delle sessioni in caso di sospetta compromissione e, ove tecnicamente supportato, vincolare l’utilizzo dei token a reti o indirizzi IP autorizzati.

- **Protezione delle postazioni tecniche e prevenzione dell’esposizione di segreti:** rafforzare la protezione e il monitoraggio degli endpoint utilizzati dagli sviluppatori, affiancandovi meccanismi di autenticazione a più fattori resistenti al *phishing* per ridurre il rischio di compromissione degli account negli accessi interattivi. Evitare l’inserimento di credenziali e token direttamente nel codice e, ove possibile, abilitare controlli automatizzati per rilevarne la presenza e bloccarne il caricamento (*secret scanning* e *push protection*).

- **Integrità dei repository e segregazione delle pipeline CI/CD:** applicare regole di *branch protection* che impongano la revisione indipendente del codice (*code review*) sui rami critici dei repository, limitando le eccezioni amministrative. Segregare gli ambienti di sviluppo da quelli deputati alla compilazione, alla firma e alla distribuzione, adottando meccanismi di firma crittografica e relativa verifica, per gli artefatti rilasciati e, ove tecnicamente applicabile, per commit e tag.

- **Monitoraggio dei log di audit:** centralizzare e analizzare i log di audit delle piattaforme di versionamento del codice sorgente e delle pipeline CI/CD, con particolare attenzione a:
- accessi effettuati da contesti geografici o infrastrutturali inconsueti;
  
  picchi anomali di richieste tramite API o clonazioni massive di repository;
  
  creazione o modifica di token, chiavi di accesso, applicazioni integrate e relative autorizzazioni;
  
  modifiche alle configurazioni delle pipeline CI/CD (es. file di *workflow*), disabilitazione di regole di protezione o *push* diretti al di fuori dei flussi di revisione ordinari.
- **Gestione del rischio sui componenti di terze parti:** mantenere un inventario aggiornato delle dipendenze software (anche mediante *Software Bill of Materials* – SBOM) per individuare tempestivamente gli asset esposti in caso di incidenti lungo la catena di approvvigionamento; correlare gli avvisi di sicurezza dei fornitori con tale inventario; acquisire pacchetti e librerie esclusivamente da canali ufficiali, verificandone l’integrità, e applicare senza ritardo gli aggiornamenti di sicurezza.

| Versione | Note | Data |
| --- | --- | --- |
| 1.0 | Pubblicato il 17-12-2026 | 17/12/2026 |
