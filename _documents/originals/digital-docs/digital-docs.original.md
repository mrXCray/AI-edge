[Original](https://docs.digital.ai/release/docs/release-notes/release-notes-release)

# Digital.ai Release 26.3.x Release Notes

Release 26.3 is focused on AI features. With Release, agents become first-class citizens in delivery pipelines: fully governed, repeatable and at scale. Check out our MCP server, Agent Orchestration tasks and Release AI chat assistant. These AI capabilities are available for both on-premises installations and the [Release SaaS edition](https://docs.digital.ai/release/docs/saas/category/release-notes).

This release includes:

## Announcements[](https://docs.digital.ai#announcements)

This section covers breaking changes and end-of-life notifications for this release.

### Known Issues in 26.3.0 to 26.3.2[](https://docs.digital.ai#known-issues-in-2630-to-2632)

The following issues affect early 26.3 releases.

**Script editing permissions (26.3.0):**Release 26.3.0 introduced a backward-compatibility issue with script editing permissions. Release 26.3.1 is a follow-up patch release that resolves this issue. For more information, see[Create and Edit Scripts Permission on Upgrade](https://docs.digital.ai#create-and-edit-scripts-permission-on-upgrade).**Service scripts on JDK 25 (26.3.0 to 26.3.2):**On a JVM installation that uses JDK 25, running`install-service.sh`

or`uninstall-service.sh`

fails with an "Unsupported class file major version 69" error. Release 26.3.3 resolves this issue.

If you are installing Release 26.3 for the first time, use 26.3.3 or later to avoid both issues. If you are upgrading, skip 26.3.0 and upgrade directly to 26.3.3 or later.

### Breaking Changes[](https://docs.digital.ai#breaking-changes)

Please review these breaking changes in Release 26.3 before upgrading:

#### Java Platform Changes[](https://docs.digital.ai#java-platform-changes)

Release 26.3 ships as a single distribution that supports both JDK 21 and JDK 25. JDK 21 remains the default, and no JDK-related configuration changes are required to continue using it after upgrading.

JDK 25 is available as an optional runtime. Switching to JDK 25 requires updating the wrapper configuration. JDK 25 does not support the Java Security Manager that earlier Release versions use to sandbox script execution. If you use scripts, switching to JDK 25 changes the security model for script execution and requires you to review your script security configuration and test affected functionality before deploying to production.

**Action Required If:**You want to run Release on JDK 25.**No Action Required If:**You want to run Release on JDK 21, the default.

For more information, see [Java Platform Changes: JDK 25 Support](https://docs.digital.ai#java-platform-changes-jdk-25-support).

#### Custom Dashboard Chart Rendering Library Upgrade[](https://docs.digital.ai#custom-dashboard-chart-rendering-library-upgrade)

The charting library ECharts used for dashboard tiles has been upgraded from version 3 to version 6 ([see the changes ↗](https://echarts.apache.org/en/changelog.html)). If you have custom dashboard tiles built via plugins that use ECharts, either via the `<echarts>`

directive or direct API calls, you may need to update your chart configuration. Default visual styling (colors, fonts, spacing) has also changed, so tiles relying on implicit defaults may render differently.

**Action Required If:**You have custom dashboard tiles built via plugins that use ECharts, either via the`<echarts>`

directive or direct API calls.**No Action Required If:**You don't have custom ECharts-based dashboard tiles.

We advise verifying customized dashboards in a non-production environment before upgrading.

#### NGINX and HAProxy Ingress Controllers Removed[](https://docs.digital.ai#nginx-and-haproxy-ingress-controllers-removed)

The Bitnami NGINX Ingress Controller, HAProxy Ingress Controller, and the community `ingress-nginx-controller`

are removed from the Helm chart, operator, and installer.

**Action Required If:**Your current installation uses one of these bundled ingress controllers.**No Action Required If:**You already provide your own ingress class and controller.

For more information, including the full migration procedure, see [Kubernetes Installation Updates: Ingress Controller Removal](https://docs.digital.ai#ingress-controller-removal).

#### TLS 1.0 and TLS 1.1 Protocol Support Removed[](https://docs.digital.ai#tls-10-and-tls-11-protocol-support-removed)

Following a security assessment, Release 26.3 removes support for the deprecated TLS 1.0 and TLS 1.1 protocols. Only TLS 1.2 and later are supported.

**Action Required If:**Any client or integration connects to Release over TLS 1.0 or TLS 1.1.**No Action Required If:**Your clients and integrations already connect to Release using TLS 1.2 or later.

For more information, see [Release Security](https://docs.digital.ai/release/docs/concept/release-security).

### End-of-Life Notifications[](https://docs.digital.ai#end-of-life-notifications)

The following features are deprecated or nearing end of support.

#### Apache Derby Removal[](https://docs.digital.ai#apache-derby-removal)

As announced in [Release 26.1](https://docs.digital.ai/release/docs/26.1/release-notes/release-notes-release#apache-derby-deprecation-notice), Apache Derby is no longer packaged with or supported by Release 26.3. Derby was previously available for configuring Live and Archive databases in demo or test environments, but was not supported for production use. This change follows the [official retirement of the Apache Derby project ↗](https://db.apache.org/derby/#Derby+Retired) in October 2025.

For more information, see [Configure the SQL repository](https://docs.digital.ai/release/docs/how-to/configure-the-xl-release-sql-repository-in-a-database).

#### Standalone Release MCP Server Deprecation[](https://docs.digital.ai#standalone-release-mcp-server-deprecation)

Digital.ai is deprecating the standalone Release MCP Server. It will remain supported through Release **26.1.5** and will be sunset on **December 31, 2026**. It now ships with a built-in MCP server via the bundled Release MCP Tools plugin, so no separate download or install is needed for supported Release versions.

**Action Required If:**You're using the standalone MCP Server. Migrate to the built-in MCP server before the sunset date.**No Action Required If:**You're already using the built-in MCP server.

For more information, see [Release MCP Tools Plugin](https://docs.digital.ai/release/docs/how-to/xlr-mcp-tools-plugin).

#### Analytics Removal from the Premium Edition[](https://docs.digital.ai#analytics-removal-from-the-premium-edition)

As of Release 26.3, the Digital.ai Release Premium Edition no longer includes the Analytics option. This change follows a shift in product focus toward AI-based solutions and insights. This applies to the Analytics dashboards, served through the Digital.ai Analytics Server connection.

The Digital.ai account team will contact customers using Analytics to discuss available options. If you are using Analytics and have questions, reach out to your Digital.ai account representative or Customer Success Manager.

## AI Features[](https://docs.digital.ai#ai-features)

Digital.ai Release 26.3 introduces new AI capabilities and expands existing ones across Agent Orchestration and AI Assistant.

### AI Assistant[](https://docs.digital.ai#ai-assistant)

AI Assistant (formerly Ask Release) is now available for on-premises Release instances. AI Assistant is an AI-powered, read-only, permission-scoped assistant that answers natural-language questions about your Release data, such as status, risks, blockers, and overdue tasks. On-premises, you deploy it with Docker alongside your existing Release instance. AI Assistant requires Digital.ai Release 26.1.5 or later with the built-in MCP server enabled through the bundled Release MCP Tools plugin.

Two deployment paths are available:

**Lab Deployment Using Docker:**Deploys Release, Keycloak, PostgreSQL, and the AI Assistant services on a single host over HTTP for testing and demos. It is not for production use and is not covered by Digital.ai support.**Production Deployment Using Docker:**Deploys AI Assistant against your existing Release instance, identity provider, PostgreSQL database, and LLM provider.

AI Assistant has been validated with a defined set of Anthropic and OpenAI models. Check the supported list before you configure a model provider.

For more information, see

### AI Agents[](https://docs.digital.ai#ai-agents)

AI Assistant now routes each conversation to an agent tuned for a specific kind of question. Every new chat starts with the Generic Agent. To use a different agent, select it from the agent selector when you start a chat. The conversation stays with that agent, so to ask a different kind of question, start a new chat. The following agents are available on-premises:

**Generic Agent:**the default agent for general questions about your Release data, such as release status, tasks, templates, folders, variables, and configurations. It is not listed in the agent selector.**Reporting Agent:**answers data questions with charts and tables, and can add results to a custom dashboard. It requires the*View reports*permission and runs queries against the Release archive database.

The Reporting Agent is a **Tech Preview feature**. It is available for evaluation and is subject to continuous improvement.

AI Assistant also includes **Task Troubleshooting**, which explains why a task failed. You launch it from the failed task's **Explain error** button in the task drawer rather than from the agent selector.

The agents you see depend on your permissions. Every agent respects your Release permissions, and results include only data you are authorized to view.

For more information, see:

### Release MCP Server[](https://docs.digital.ai#release-mcp-server)

The Release MCP Server is now bundled with Release by default and requires no separate installation. The Release MCP Tools Plugin provides the tools for the MCP server. It is enabled by default and can be turned on or off, along with read-only mode, in **System Settings** > **AI Settings**. It provides the tools that AI Assistant and other MCP-compatible clients, such as Claude Code, Cursor, Claude Desktop, Visual Studio Code, and GitHub Copilot, use to work with releases, templates, tasks, and variables.

For more information, see [Release MCP Tools Plugin](https://docs.digital.ai/release/docs/how-to/xlr-mcp-tools-plugin).

### Agent Orchestration[](https://docs.digital.ai#agent-orchestration)

The following updates are introduced for Agent Orchestration:

- The Agent Orchestration Container plugin is now released as an official Digital.ai plugin. It was previously available as a community plugin.

- Added
**Anthropic**as a supported LLM provider, alongside OpenAI, Gemini, and Digital.ai LLM. The**AI: Prompt**,**AI: Chat**, and**AI: Agent**tasks can now connect to Anthropic Claude models through an**AI Model: Anthropic**connection, which takes an API key and a model name (for example`claude-opus-4-5`

). - The MCP Server connection and the Digital.ai LLM AI Model connection now support
**OAuth2**as an authentication method, alongside the existing options. Both support a`Client Credentials`

or`Password`

grant type, using the same set of fields:**Access token URL**,**Username**,**Password**,**Client secret**, and**Scope**. MCP Server connections also gained two optional**Secret Header**fields, for sending sensitive header values without exposing them in the plain**Headers**table. - Starting with Release 26.3,
**Release LLM Integration Container plugin**has been renamed to**Agent Orchestration Container plugin**. - The
**AI Model: Digital.ai LLM**connection now supports model aliases. The**Model**field is renamed**Model or Alias**, and it accepts either a provider model ID or a system model alias, such as`dai-chat-general`

. A platform administrator maps the alias to a list of provider models in priority order, and the Digital.ai LLM Service resolves it to a concrete model, so the connection keeps working when the underlying models change. System alias names start with`dai-`

. - The
**MCP: Call Tool**task now renders a**Tool input**form generated from the selected tool's JSON Schema, instead of a raw JSON textarea. Required fields are marked as required, and fields with a schema default value are pre-filled automatically. Complex or unsupported schema types, such as nested objects or`oneOf`

/`anyOf`

compositions, fall back to a JSON textarea for that field. If the tool's schema cannot be loaded, the raw JSON textarea is shown for the entire Input property as before.

For more information, see [Agent Orchestration Container Plugin](https://docs.digital.ai/release/docs/how-to/container-llm-integration-plugin).

## Python 3 Support for Release Automation[](https://docs.digital.ai#python-3-support-for-release-automation)

This release extends Python support for Release automation with a standalone API client, a new SDK task, and direct API access from the Python 3 Script (Container) task.

### Python 3 Script Task[](https://docs.digital.ai#python-3-script-task)

This release adds the following updates to the Python 3 Script task:

#### ApiBaseTask for the Python SDK[](https://docs.digital.ai#apibasetask-for-the-python-sdk)

Added `ApiBaseTask`

, a `BaseTask`

subclass that provides a pre-configured, cached Release API client. It exposes each `com.xebialabs.xlrelease.api.v1`

wrapper as a property, such as `releaseApi`

, `phaseApi`

, and `taskApi`

.

For more information, see [Digital.ai Release Integration Python SDK Overview](https://docs.digital.ai/release/docs/how-to/overview-python-sdk).

#### Direct API Access in the Python 3 Script (Container) Task[](https://docs.digital.ai#direct-api-access-in-the-python-3-script-container-task)

The Python 3 Script (Container) task now provides direct access to the Release API and current-context helpers. Scripts can read and update releases, phases, tasks, and variables without writing boilerplate.

For more information, see [Python 3 Script (Container) task](https://docs.digital.ai/release/docs/how-to/container-python3-plugin).

#### Jython to Python 3 Migration Guide[](https://docs.digital.ai#jython-to-python-3-migration-guide)

Added a guide for migrating Release automation from the Jython Script task to the Python 3 Script (Container) task. A helper tool is available in a public repository to automate parts of the conversion. It is not officially supported by Digital.ai.

For more information, see [Migrate Jython Script to Python 3 Script (Container)](https://docs.digital.ai/release/docs/how-to/migrate-jython-to-python3).

### Python 3 Release API Client[](https://docs.digital.ai#python-3-release-api-client)

Added a standalone Python 3 client library, `digitalai-release-api-client`

, for the Release REST API. It connects to a Release instance and exposes each REST endpoint as a method, using the same imports, domain classes, and camelCase methods as the Jython API, and returns typed Pydantic models. The client works with both Release SaaS and self-hosted instances.

For more information, see [Digital.ai Release API Client](https://docs.digital.ai/release/docs/how-to/release-python-api-client).

## Deployment Visibility and Versioning[](https://docs.digital.ai#deployment-visibility-and-versioning)

This release introduces the following deployment visibility and versioning updates:

### Live Deployments[](https://docs.digital.ai#live-deployments)

This release introduces the following Live Deployments updates:

#### Live Deployment Cards[](https://docs.digital.ai#live-deployment-cards)

Live Deployments page usability has been improved so each deployment card shows the most essential information, cards are shorter and easier to scan, and additional details are shown on hover.

For more information, see [Live Deployment Dashboard](https://docs.digital.ai/release/docs/how-to/live-deployments-dashboard).

#### External Links on Live Deployment Cards[](https://docs.digital.ai#external-links-on-live-deployment-cards)

Live Deployment cards now display external links supplied by the Argo CD deployment provider. Links are populated from Argo CD application annotations that use the `link.argocd.argoproj.io/`

prefix, giving you quick access to related external resources directly from the Live Deployments dashboard.

For more information, see [Live Deployment Dashboard](https://docs.digital.ai/release/docs/how-to/live-deployments-dashboard#external-links).

#### Folder-Level Applications and Environments[](https://docs.digital.ai#folder-level-applications-and-environments)

The **View Live deployments** and **Edit Live deployments** folder permissions now also apply to the **Applications** and **Environments** pages in a folder. See [Permission Updates](https://docs.digital.ai#permission-updates).

### Git Folder Versioning[](https://docs.digital.ai#git-folder-versioning)

This release introduces the following Git folder versioning improvements:

#### Relative Path References[](https://docs.digital.ai#relative-path-references)

Previously, all path template and folder references were stored as absolute paths. Now, references within a versioned folder structure are stored as relative paths, which makes versions portable across environments.

When applying a version to a different folder, internal references resolve automatically to the new location, with no broken links or manual path fixes. External references (outside the versioned folder) remain absolute.

For more information, see [GitOps-enabled Folder Versioning](https://docs.digital.ai/release/docs/how-to/using-gitops-version-control#relative-path-references).

#### Preserve Inheritance State in Git Folder Versioning[](https://docs.digital.ai#preserve-inheritance-state-in-git-folder-versioning)

Git folder versions now remember whether a folder inherits its permissions and notifications from its parent. Previously, even when a folder was set to inherit, applying a version stopped the inheritance and gave the folder its own fixed copy of those settings (for notifications, this unchecked the **Inherit notifications from parent folder** option). Now, applying a version keeps the folder inheriting from its parent, just as it was when you saved.

Separately, if a task points to a team that no longer exists, applying a version now removes that team from the task automatically, and Release shows a warning listing the affected tasks.

For more information, see [Inheritance Configuration in Folder Versioning](https://docs.digital.ai/release/docs/how-to/using-gitops-version-control#inheritance-configuration-in-folder-versioning).

## Reporting, Automation and APIs[](https://docs.digital.ai#reporting-automation-and-apis)

This release introduces the following reporting and export enhancements:

### Webhook Container Task[](https://docs.digital.ai#webhook-container-task)

Added a new Webhook Container plugin with the **JSON Webhook (Container)** task. Unlike the built-in Webhook task, which runs on the Release server, this task runs on a Release Runner. This lets your pipelines call endpoints that the server cannot reach, such as applications inside your own network.

The task can send GET, PUT, POST, DELETE, and PATCH requests, sign in with a username and password or a token, add custom and hidden headers, connect through a proxy, and pull up to three values out of the response.

For more information, see [Webhook Container Task](https://docs.digital.ai/release/docs/how-to/container-webhook-plugin).

### Reporting and Export[](https://docs.digital.ai#reporting-and-export)

This release introduces the following reporting and export enhancements:

#### Custom Logo in Exported Reports[](https://docs.digital.ai#custom-logo-in-exported-reports)

Exported reports now display the custom logo configured in **System Settings** > **General** > **Logo**. This applies to audit reports (including user permission and runner reports) and custom dashboard PDF exports. If no custom logo is configured, reports continue to use the default Digital.ai logo.

For more information, see [General Settings](https://docs.digital.ai/release/docs/how-to/configure-general-settings).

#### Dashboard PDF Export[](https://docs.digital.ai#dashboard-pdf-export)

PDF exports for custom dashboards now capture the dashboard at 100% screen resolution regardless of your browser zoom level. If the dashboard content does not fit on a single page, Release splits it across multiple pages and adds a continuation note.

For more information, see [Using Release Dashboards](https://docs.digital.ai/release/docs/how-to/using-the-release-dashboard#export-as-pdf).

### Blackout Management API[](https://docs.digital.ai#blackout-management-api)

Blackout period management is now exposed as a public API. Available through the REST API and the Jython API, it supports:

- Adding, retrieving, listing, updating, and deleting blackout periods.
- Checking whether the current time falls within a blackout.

For more information, see [Manage Blackouts via API](https://docs.digital.ai/release/docs/how-to/set-blackout-period#manage-blackouts-via-api).

## Connections and Variables[](https://docs.digital.ai#connections-and-variables)

This release introduces the following connection updates:

### Connection Improvements[](https://docs.digital.ai#connection-improvements)

This release introduces the following connection improvements:

#### Duplicate Connection[](https://docs.digital.ai#duplicate-connection)

You can now duplicate an existing connection at the folder and global level to quickly set up a new connection with the same configuration. The copy is created in the same location. This is ideal for configuring connections across multiple environments like DEV, STAGE, and PROD.

Duplicating a connection carries over all configuration fields, except credential fields such as passwords and API keys, which must be re-entered. Password variables are preserved when the source connection uses variable references. After duplicating, update the title (suffixed with "copy"), credentials, and any environment-specific settings.

For more information, see [Duplicating a Connection](https://docs.digital.ai/release/docs/concept/connections#duplicating-a-connection).

#### Connection Deletion[](https://docs.digital.ai#connection-deletion)

Completed and aborted releases that reference a connection no longer prevent the connection from being deleted. A connection can be deleted as long as it is not referenced by an active release, trigger, or other active configuration.

For more information, see [When a Connection Cannot Be Deleted](https://docs.digital.ai/release/docs/concept/connections#when-a-connection-cannot-be-deleted).

#### Connection Title Check[](https://docs.digital.ai#connection-title-check)

When creating or editing a connection, Release now warns if another connection of the same type already uses that title. This makes connections easier to tell apart when selecting one in a task. The warning is informational, and the connection can still be saved. Global connections are checked against other global connections. Folder-level connections are checked across the folder hierarchy, including parent folders and subfolders.

For more information, see [Duplicate Connection Title Check](https://docs.digital.ai/release/docs/concept/connections#duplicate-connection-title-check).

#### View Connections Permission[](https://docs.digital.ai#view-connections-permission)

Added a new **View connections** folder-level permission for read-only access to configured connections. See [Permission Updates](https://docs.digital.ai#permission-updates).

### Variable Enhancements[](https://docs.digital.ai#variable-enhancements)

This release includes the following improvements to working with variables:

#### Variable Autocomplete in Description Fields[](https://docs.digital.ai#variable-autocomplete-in-description-fields)

Description fields on the Template, Release, and Workflow properties pages now suggest and resolve variables, including folder variables. Typing `${`

in a description field displays a suggestion list, and a saved description shows the resolved variable values.

For more information, see [Variable Autocomplete in Description Fields](https://docs.digital.ai/release/docs/concept/variables-in-xl-release#variable-autocomplete-in-description-fields).

#### List and List Box Variable Value Search[](https://docs.digital.ai#list-and-list-box-variable-value-search)

On the Create Release page and the Triggers page, you can now search List and List box variable values by typing a substring. This makes it easier to find and set the correct value in variables that have long lists of possible values.

For more information, see [Searching List and List Box Variable Values](https://docs.digital.ai/release/docs/how-to/create-release-variables#searching-list-and-list-box-variable-values).

#### Variable List Improvements[](https://docs.digital.ai#variable-list-improvements)

The variable search now indicates when a filter is applied, and a variable counter reflects the filtered results. The list header stays fixed while you scroll, which helps with long variable lists.

On a release variable list, the release and folder variable toggle displays total variable counts. These totals do not change when a filter is applied.

For more information, see [Searching Release Variables](https://docs.digital.ai/release/docs/how-to/create-release-variables#searching-variables).

#### Run As Password Variables Preserved in Child Releases[](https://docs.digital.ai#run-as-password-variables-preserved-in-child-releases)

When the **Password** release property references a password variable, a Create Release task now passes the variable reference to the child release instead of the password value. The child release resolves the variable when its tasks run.

The **Enable passing Run As password variables to child releases** setting in **System Settings** > **Tasks** controls this behavior and is selected by default.

The password variable must be in scope for the child release. Global password variables and secret manager references are always in scope. A folder password variable is in scope only when the destination folder for the child release is in the same folder or a child of that folder. A release password variable is never in scope of the child release. If the password variable is not in scope for the child release, the Create Release task will fail.

For more information, see [Passing the Run As Password to Child Releases](https://docs.digital.ai/release/docs/how-to/create-a-create-release-task#passing-the-run-as-password-to-child-releases).

## Working with Releases[](https://docs.digital.ai#working-with-releases)

This release introduces the following user interface and functional enhancements:

### Timezone Support[](https://docs.digital.ai#timezone-support)

Each user can now individually set the timezone Release uses to display dates and times, instead of relying only on their browser's timezone. Set this under **Profile settings** > **Personal Regional Settings**, choosing from the list of available timezones, each shown with its UTC offset, for example `UTC+01:00 Europe/Amsterdam`

.

Changing your timezone updates dates and times to reflect the newly chosen timezone, including the Release flow page, Task details, list pages, filters, and other pages. Every release page also shows a timezone pill with the current UTC offset, for example `UTC+02:00`

. Hover over the pill to see the full timezone name.

YAML representations of releases and templates, including the template code preview and Git folder versioning, and audit reports continue to use the server timezone where Release is running. The audit report includes details indicating the timezone used.

For more information, see [Timezone](https://docs.digital.ai/release/docs/how-to/configure-profile-settings#timezone).

### Task Drawer Changes[](https://docs.digital.ai#task-drawer-changes)

This release introduces the following Task Drawer changes:

#### Unsaved Changes in Script Fields[](https://docs.digital.ai#unsaved-changes-in-script-fields)

Release now preserves unsaved changes to script fields in the Task Drawer within your session so you don't lose work when navigating away from a task. This applies to the Script field in Jython Script, Groovy Script, and Webhook: Wait for JSON Event tasks, to precondition and failure handler scripts, and to custom tasks that include a script editor component. Unsaved changes are cleared on login. Unsaved changes are not considered when a task starts executing.

When a script field has unsaved changes, an unsaved changes badge appears in the Script editor field, an orange badge marks the affected tab in the Task Drawer, and the task card turns orange in the Template and Release Flow pages.

For more information, see [Managing Tasks with the Task Drawer](https://docs.digital.ai/release/docs/how-to/working-with-tasks-using-new-task-drawer#unsaved-changes-in-script-fields).

#### Configuration Indicators for Preconditions and Failure Handlers[](https://docs.digital.ai#configuration-indicators-for-preconditions-and-failure-handlers)

The **Conditions** tab in the Task Drawer now shows a badge indicating the configuration state of preconditions and failure handlers, so you can see at a glance what is configured.

**Blue badge**– the precondition or failure handler is configured and saved.**Orange badge**– the precondition or failure handler script has unsaved changes.

For more information, see [Managing Tasks with the Task Drawer](https://docs.digital.ai/release/docs/how-to/working-with-tasks-using-new-task-drawer#conditions).

#### Connection Selection[](https://docs.digital.ai#connection-selection)

The connection picker in the Task Drawer now groups connections by folder, either global or a specific folder path, and displays the URL for each connection when it's configured in the connection settings. This helps you pick the right one when connections share similar names. Each entry also includes a link to open the connection details, available if you have the **View connections** or **Edit connections** permission for the folder where the connection is defined.

For more information, see [Using the Saved Connection](https://docs.digital.ai/release/docs/concept/connections#example-using-the-saved-connection).

### Filtering Improvements[](https://docs.digital.ai#filtering-improvements)

This release introduces the following filtering improvements:

#### Task Filtering[](https://docs.digital.ai#task-filtering)

-
The

**Task Ownership**filter on the**Tasks**page has been updated with more granular options for filtering unassigned tasks:**No user assigned**– Shows tasks that have no user assigned. A team may or may not be assigned to these tasks.**No user/team assigned**(renamed from*Unassigned tasks*) – Shows tasks that have neither a user nor a team assigned.

-
A new

**Task Type**filter has been added to narrow down tasks based on their type. You can select the task type from the dropdown, which includes:- Core tasks (for example, GATE, Manual, Notification)
- Script tasks (Groovy, Jython, External scripts)
- Integration tasks (for example, Agility, Argo CD, Jira, OpenShift)


For more information, see [Filtering Tasks](https://docs.digital.ai/release/docs/how-to/using-the-task-overview#filtering-tasks).

#### Inline Filtering[](https://docs.digital.ai#inline-filtering)

You can now change a filter's value directly from its pill. Click the value displayed and choose a new one. This works on every page that uses the new filters, including Releases, Templates, Tasks, Workflow Templates, Workflow Executions, and Runners.

### Comments Preserved in Status-Change Dialogs[](https://docs.digital.ai#comments-preserved-in-status-change-dialogs)

Comments entered in status-change dialogs for tasks or releases (such as Completing, Failing, Skipping, or Aborting) are now saved in your browser. This prevents comments from being lost if you accidentally click away. Your comment will be restored the next time you open the same dialog, and will only be cleared when the status change is submitted or explicitly canceled.

### Homepage Layout Updates[](https://docs.digital.ai#homepage-layout-updates)

The default Homepage layout has an updated tile layout, including a **My tasks** tile listing tasks assigned to the user In progress, Pending, or Failed states, sorted by due date, soonest first.

- If you haven't customized the Homepage before, no action is required. The updated layout appears after upgrading, when setting up a new environment, or when enabling the Homepage for the first time.
- If you've customized the Homepage, there's no impact. The current layout is preserved, and you can add the My tasks tile manually after the upgrade.

For more information, see [Release Homepage](https://docs.digital.ai/release/docs/how-to/new-home-page-dashboard).

## Plugins and Integrations[](https://docs.digital.ai#plugins-and-integrations)

The following plugins and integrations have been updated or added in this release.

### Argo CD Container Plugin[](https://docs.digital.ai#argo-cd-container-plugin)

The following updates are introduced for the Argo CD Container plugin:

- Added
**App Annotations**and**App Labels**fields to the**Create Application (Container)**and**Update Application (Container)**tasks. Define these as key-value pairs to apply annotations and labels to the Argo CD application.

- Added a
**Refresh**field to the**Sync Application (Container)**task to control manifest refresh before sync. Set it to`none`

for no refresh,`normal`

to re-fetch and re-render using the repo cache, or`hard`

to ignore the repo cache.

- Added a
**Cluster Name**field to the**Create Application (Container)**,**Update Application (Container)**, and**Check if ArgoCD Application Already Exists (Container)**tasks. Use it to identify the destination Kubernetes cluster by name instead of by URL. Provide either**Cluster URL**or**Cluster Name**, not both.

For more information, see [Argo CD Container Plugin](https://docs.digital.ai/release/docs/how-to/container-argocd-plugin).

### Argo CD Plugin[](https://docs.digital.ai#argo-cd-plugin)

The following updates are introduced for the Argo CD plugin:

- Added a new
**Terminate Argo CD Operation**task to force-stop a running Argo CD operation (sync, pre-hook, post-hook, or rollback) on an application. Useful for resolving stalled synchronizations without manual intervention.

- The
**Create Or Update Application**task now supports an**Ignore Differences YAML**field. Use it to add`ignoreDifferences`

rules to the Argo CD application manifest so that Argo CD excludes specific fields from drift detection. - Enhanced the
**Sync Application**task to reliably refresh and sync application changes.

For more information, see [Argo CD Plugin](https://docs.digital.ai/release/docs/how-to/argocd-plugin).

### Conjur Plugin[](https://docs.digital.ai#conjur-plugin)

The Conjur plugin now supports OAuth 2.0 authentication for server connections, enabling token-based (JWT) authentication for CyberArk Conjur Cloud (SaaS) connections.

For more information, see [Conjur Plugin](https://docs.digital.ai/release/docs/how-to/install-conjur-plugin).

### Deploy Plugin[](https://docs.digital.ai#deploy-plugin)

The following updates are introduced for the Deploy plugin:

- The Deploy plugin now supports
**PAT (Personal Access Token)**as a new authentication method for the Deploy Server connection. - The Digital.ai Deploy CI task now fails a search for a non-existent CI only when the
**Throw on fail**option is enabled.

- Deploy tasks now support Unicode characters, such as emoji, in deployment output.
- Deployment errors from Deploy are now shown in the corresponding Release task output, making it easier to identify the cause of a deployment failure.
- The plugin now uses the JDK truststore instead of the Python certificate bundle for API requests to Deploy, adding support for user-configured custom certificates.

For more information, see [Deploy Plugin](https://docs.digital.ai/release/docs/how-to/standard-xld-plugin).

### GitLab Plugin[](https://docs.digital.ai#gitlab-plugin)

The following updates are introduced for the GitLab plugin:

- Added
`Retry wait time`

and`Maximum retries`

fields to the**Trigger Pipeline**task to control polling behavior when checking pipeline status.

- Enhanced the
**Query Project**task. Added a**Kind**input field to filter projects by namespace kind (for example, group or user), and expanded the output properties to return HTTP URL, Project Name, Namespace, Default Branch, Web URL, SSH URL, and Visibility in addition to Project ID.

For more information, see [GitLab Plugin](https://docs.digital.ai/release/docs/how-to/gitlab-plugin).

### HashiCorp Vault Plugin[](https://docs.digital.ai#hashicorp-vault-plugin)

The following updates are introduced for the HashiCorp Vault plugin:

- Fixed namespace handling so the plugin works correctly with Vault Enterprise. The
`X-Vault-Namespace`

header is now sent on both authentication and secret requests when a namespace is configured, and only when the namespace is set. - External variable lookup now works with the KV v2 secrets engine, in addition to the engines already supported.

For more information, see [HashiCorp Vault Plugin](https://docs.digital.ai/release/docs/how-to/install-hashicorp-vault-plugin).

### Jira Plugin[](https://docs.digital.ai#jira-plugin)

The following updates are introduced for the Jira plugin:

- Cloud connections now use version 3 of the Jira APIs. Server connections continue to use version 2.

- The
**Create Issue Json**task now converts rich text fields, such as description and environment, to Atlassian Document Format when a cloud connection is used.

For more information, see [Jira Plugin](https://docs.digital.ai/release/docs/how-to/jira-plugin).

### Remote Completion Plugin[](https://docs.digital.ai#remote-completion-plugin)

Remote Completion now accepts replies in which an email watermarking gateway has replaced the spaces after `ACTION:`

, `TASK_ID:`

, and `SIGNATURE:`

with non-ASCII characters.

For more information, see [Use Remote Completion Task](https://docs.digital.ai/release/docs/how-to/using-the-remote-completion-plugin).

### ServiceNow App Integration[](https://docs.digital.ai#servicenow-app-integration)

Added support for **Personal Access Token (PAT) authentication** in the ServiceNow extension's Release connection configuration. You can now connect to Release instances using PAT authentication instead of basic credentials.

For more information, see [ServiceNow App Integration for Release](https://docs.digital.ai/release/docs/how-to/xl-release-integration-with-servicenow-app).

### ServiceNow Plugin[](https://docs.digital.ai#servicenow-plugin)

The following updates are introduced for the ServiceNow plugin:

- The
**Wait for Status**task now displays polling retry information in the task status line instead of generating individual activity log entries, reducing unnecessary log volume. - The
**Find Records by Query**task now returns records that have empty field values, including on Oracle databases.

For more information, see [ServiceNow Plugin](https://docs.digital.ai/release/docs/how-to/servicenow-plugin).

### Tekton Container Plugin[](https://docs.digital.ai#tekton-container-plugin)

The following updates are introduced for the Tekton Container plugin:

**Get Pipeline Run (Container)**now exposes Tekton`status.results`

as a new**Pipeline run results**output property. Results are returned as key-value pairs, allowing Release to retrieve custom pipeline outputs such as plan hashes or deployment statuses produced by downstream Tekton tasks.- Added a new
**Delete Pipeline Run (Container)**task to delete an existing Tekton`PipelineRun`

from the cluster. Use this to clean up runs generated during a release and avoid accumulation in the cluster.

For more information, see [Tekton Container Plugin](https://docs.digital.ai/release/docs/how-to/container-tekton-plugin).

### Terraform Enterprise Plugin[](https://docs.digital.ai#terraform-enterprise-plugin)

Added a new plugin that integrates [Terraform Enterprise ↗](https://developer.hashicorp.com/terraform/enterprise) and Terraform Cloud into release pipelines.

This plugin enables you to manage Terraform infrastructure using the following tasks:

**Apply Run**– Apply an existing Terraform run by its run ID.**Create Config Version**– Create an upload-ready configuration version and return its upload URL.**Create Run**– Queue a Terraform plan and apply run against a workspace.**Create Variable**– Create or update a workspace variable, including HCL and sensitive values.**Create Workspace**– Create a workspace in the configured organization.**Delete Workspace**– Delete an existing workspace.**Get Run**– Retrieve a run by ID, or the latest run for a workspace.**Get Workspace State**– Read a workspace's state serial, resource count, and Terraform outputs.

For more information, see [Terraform Enterprise Plugin](https://docs.digital.ai/release/docs/how-to/terraform-enterprise-plugin).

## Installation and Upgrades[](https://docs.digital.ai#installation-and-upgrades)

This section covers the support policy, upgrade instructions, and Kubernetes installation updates for this release.

### Support Policy[](https://docs.digital.ai#support-policy)

See [Digital.ai Support Policy](https://docs.digital.ai/release/support-matrix).

### Upgrade Instructions[](https://docs.digital.ai#upgrade-instructions)

The upgrade process depends on your current and target Digital.ai Release versions.

For upgrade instructions, see:

#### Updated System Requirements[](https://docs.digital.ai#updated-system-requirements)

Release 26.3 supports the following latest versions of Java, operating systems, and databases. Before upgrading, ensure your environment meets the following requirements:

-
**JDK**: Runs on**JDK 21**(default) and**JDK 25**

*(JDK 25 requires configuration changes. See*[Configure the JDK Version for Release](https://docs.digital.ai/release/docs/how-to/configure-jdk-version). The JDK 21 limitations described later apply only when the recommended JDK 25 configuration changes are made.) -
**Windows Server**:**2025**

*(2022 is no longer supported)* -
**RHEL**:**9.x / 10.x**

*(8.x is no longer supported)* -
**PostgreSQL**:**18.3 / 17.9**

*(18.0 and 17.6 are no longer supported)* -
**MySQL**:**9.7 LTS / 8.4 LTS** -
**Oracle**:**26ai LTS / 19c LTS**

*(23ai LTS is no longer supported)* -
**SQL Server**:**2025 (17.0) / 2022 (16.0)**

*(2019 (15.0) is no longer supported)*

For more information, see [Installation Prerequisites](https://docs.digital.ai/release/docs/concept/requirements-for-installing-xl-release).

### Kubernetes Installation Updates[](https://docs.digital.ai#kubernetes-installation-updates)

This release introduces the following Kubernetes installation updates:

#### New `xl kube apply`

Command[](https://docs.digital.ai#new-xl-kube-apply-command)

A new `xl kube apply`

command lets you apply previously generated Kubernetes manifest files directly to a cluster without requiring an answers file or blueprints. Use it to reuse generated files from a dry run or a previous install/upgrade in another compatible environment, or to repeat an install or upgrade without regenerating templates.

Required options: `-f`

(path to generated templates directory), `-n`

(namespace), and `--server-type`

(`deploy`

, `release`

, or `release-runner`

).

For more information, see [xl kube apply Command Reference](https://docs.digital.ai/release/docs/xl-platform/operator/xl-kube#xl-kube-apply).

#### Ingress Controller Removal[](https://docs.digital.ai#ingress-controller-removal)

The bundled Bitnami NGINX, HAProxy, and community `ingress-nginx-controller`

components are removed. The installer no longer installs or manages an ingress controller. The default value for the ingress type prompt on non-OpenShift platforms is now `external`

. You must bring your own ingress controller or select `none`

and configure ingress later.

For more information, see [Migrate to an External Ingress Controller](https://docs.digital.ai/release/docs/xl-platform/operator/xl-op-migrate-ingress-controller).

#### OpenShift: CNPG Operator SCC Troubleshooting[](https://docs.digital.ai#openshift-cnpg-operator-scc-troubleshooting)

On OpenShift, the CloudNativePG (CNPG) PostgreSQL operator pod may fail to start when no Security Context Constraint grants its service account the required UID (`runAsUser: 10001`

). A troubleshooting entry with the remediation command is now documented.

For more information, see [Troubleshoot Install or Upgrade on Kubernetes](https://docs.digital.ai/release/docs/xl-platform/operator/xl-op-release-troubleshoot#openshift-postgresql-cnpg-operator-pod-blocked-by-security-context-constraints).

`xl kube clean`

Improvements[](https://docs.digital.ai#xl-kube-clean-improvements)

`xl kube clean`

now generates or gracefully skips a missing`kubernetes/template`

directory instead of failing with a "no such file or directory" error.`xl kube clean`

now detects both 25.3.x naming (`ingress-nginx-controller`

) and 26.1+ naming (`dai-ingress-nginx-controller`

) and prompts to remove the old resources.

## Administration[](https://docs.digital.ai#administration)

This release introduces the following administration updates:

### Java Platform Changes: JDK 25 Support[](https://docs.digital.ai#java-platform-changes-jdk-25-support)

Release 26.3 ships as a single distribution that supports both JDK 21 and JDK 25. JDK 21 remains the default, and no JDK-related configuration changes are required to continue using it after upgrading. JDK 25 is available as an optional runtime.

If you use script tasks, switching to JDK 25 changes the security model for script execution and should be treated as a breaking change. Review your script security configuration and test your scripts in a lab environment before deploying Release with JDK 25.

-
**JDK 21 (default):**Existing deployments can continue using JDK 21 after upgrading. The Java Security Manager and the`script.policy`

file continue to provide sandboxing for script tasks. Free security updates for some JDK 21 distributions end in September 2026. -
**JDK 25 (optional):**The Java Security Manager is no longer available. Release uses its script security configuration, rather than the Security Manager and`script.policy`

, to restrict script behavior. Review[Configure Script Security](https://docs.digital.ai/release/docs/how-to/configure-script-security)before running scripts on JDK 25. To switch JDK versions, see[Configure the JDK Version for Release](https://docs.digital.ai/release/docs/how-to/configure-jdk-version). -
**Action Required If:**- You use script tasks with sandboxing enabled on JDK 21 and your JDK 21 distribution stops receiving free security updates after September 2026.
- You use script tasks and switch to JDK 25.

-
**No Action Required If:**- You do not use script tasks in Release.
- You use script tasks with sandboxing disabled and remain on JDK 21.
- You remain on JDK 21 and your JDK distribution continues to receive free security updates after September 2026.


If you are unsure whether sandboxing is enabled, check your Release runtime configuration or contact [Customer Support ↗](https://support.digital.ai).

JDK 21 distributions with free support beyond September 2026 include Eclipse Temurin, Microsoft Build of OpenJDK, Amazon Corretto, OpenLogic, Red Hat, Ubuntu, and Azul Zulu builds. Support policies and lifecycles can change, so verify the support lifecycle for your distribution with its vendor.

This release introduces the following script security hardening changes on JDK 25:

-
**Java class access:**Configure Java class access with the`xl.security.scripting.sandbox.allowedJavaClasses`

and`xl.security.scripting.sandbox.deniedJavaClasses`

settings in`xl-release.conf`

. The`script.policy`

file is not used to control Java class access on JDK 25. -
**Script authoring permission:**A new**Create and edit scripts**global permission controls who can author scripts and script-based configuration. Restrict this permission to trusted users, particularly in JDK 25 deployments where the Java Security Manager is unavailable. See[Permission Updates](https://docs.digital.ai#permission-updates).Known Issue##### Create and Edit Scripts Permission on Upgrade

[](https://docs.digital.ai#create-and-edit-scripts-permission-on-upgrade)Release 26.3.0 does not assign this permission to any role by default, so after upgrade, non-administrator users can no longer edit script tasks, precondition and failure handler scripts, trigger filter rule scripts, or connection authentication scripts.

Workaround: add the

**Authenticated Users**role to the**Create and edit scripts**permission in**Settings**>**Users and permissions**>**Permissions**.Release 26.3.1 fixes this by granting the permission to all authenticated users by default, so skip 26.3.0 and upgrade directly to 26.3.1 or later.

-
**Restricted Jython functions:**The recommended Jython restricted-functions configuration described in[Static Script Validation](https://docs.digital.ai/release/docs/how-to/configure-script-security#static-script-validation)can prevent scripts that previously ran successfully from executing. These restrictions are recommendations and can be customized to meet the security requirements for your deployment. If you apply the recommended restrictions on JDK 25, test functionality that executes scripts in a non-production environment before deploying the configuration to production.

### Local Logout for OIDC[](https://docs.digital.ai#local-logout-for-oidc)

Release now supports a local-only logout for OIDC single sign-on (SSO) setups. A new optional configuration property, `xl.security.auth.providers.oidc.localLogoutRedirectUri`

, controls the logout behavior:

- When
**not set**(default), logout works as before. Release directs the user to the Identity Provider's end-session endpoint, the IDP session is terminated, and the user is presented with the IDP login screen. - When
**set**, logging out of Release clears only the local Release session and redirects the user to the specified URL. Release does not call the IDP end-session endpoint, so the SSO session at the Identity Provider stays active.

This is useful when Release shares an SSO session with other services. For example, if you point `localLogoutRedirectUri`

to a second SSO-enabled service, a user who logs out of Release is redirected to that service without being prompted to log in again.

For more information, see [Set up the OpenID Connect (OIDC) Authentication for Release](https://docs.digital.ai/release/docs/concept/xl-release-oidc-authentication).

### Permission Updates[](https://docs.digital.ai#permission-updates)

This release introduces the following permission updates:

**Added permissions:**

**Create and edit scripts**, a new[global permission](https://docs.digital.ai/release/docs/how-to/configure-permissions#available-permissions)that controls who can author scripts and script-based configuration. Restrict this permission to trusted users, particularly on JDK 25 deployments where the Java Security Manager is unavailable. See[Configure Script Security](https://docs.digital.ai/release/docs/how-to/configure-script-security).**View connections**, a new folder-level permission that lets users view configured connections and their details, without allowing them to create, edit, delete, or test connections. See[Folder Teams and Permissions](https://docs.digital.ai/release/docs/how-to/configure-release-teams-and-permissions#connections).

**Updated permission behavior:**

- The
**View Live deployments**and**Edit Live deployments**folder permissions now also apply to the**Applications**and**Environments**pages in a folder. See[Folder Teams and Permissions](https://docs.digital.ai/release/docs/how-to/configure-release-teams-and-permissions#live-deployments). - Users who have the
**Edit security**permission but not the**Admin**permission no longer see roles that include the**Admin**permission. Such a role is not listed in the**Roles**column on the**Permissions**page and does not appear in the dropdown when you type a role name, so these users cannot assign permissions to it or remove permissions from it. See[The Permissions Page](https://docs.digital.ai/release/docs/how-to/configure-permissions#the-permissions-page).

### Release Archiving[](https://docs.digital.ai#release-archiving)

You now have more control over when a finished release is archived or deleted. Release administrator users can configure a custom archiving age for individual releases or templates.

**Custom archiving or deletion age**– Set a custom age, in hours or days, on a release or template to override the global setting. The age determines how long a completed or aborted release waits before it is eligible to be archived or deleted. Leave the value empty to use the global setting. Set it to`0`

to make the release eligible for archiving or deletion immediately after it completes or aborts.**Archive on demand**– Archive a release without waiting for its archiving age to elapse. Select**Archive release**from the three-dot menu on the**Releases**page, select multiple releases and choose**Archive**from the main actions, or use the Release REST API. The release becomes eligible for archiving immediately and is picked up by the next archiving job run.

For more information, see [Setting a Custom Archiving Age](https://docs.digital.ai/release/docs/concept/how-archiving-works#setting-a-custom-archiving-or-deletion-age) and [How to Archive a Release on Demand](https://docs.digital.ai/release/docs/concept/how-archiving-works#how-to-archive-a-release-on-demand).

### Runner Updates[](https://docs.digital.ai#runner-updates)

This release introduces the following Runner updates:

#### CA Certificate Propagation to Executors[](https://docs.digital.ai#ca-certificate-propagation-to-executors)

The runner can now automatically propagate the same CA certificate to all executor environments (Kubernetes pods and Docker containers) instead of setting it on every connection separately. When `RELEASE_RUNNER_REST_CLIENT_CA`

is configured with a path to a PEM file, the certificate is shared with all task executors launched by that runner.

For more information, see [Run Release Runner With TLS Support](https://docs.digital.ai/release/docs/how-to/release-remote-runner-tls).

#### Runner Configuration Templates[](https://docs.digital.ai#runner-configuration-templates)

You can now create runner configuration templates in **Connections** and
automatically apply them to newly registered runners.

The active template, selected on the **Runners** page, overrides runner defaults only
for the fields it defines. Fields left empty keep the runner's default values.

Templates can define **capabilities**, **capacity**, **eviction time**, **idle time to live**, and
**registry settings**, making it easier to standardize runner configurations and support
autoscaling.

For more information, see [Runner Configuration Templates](https://docs.digital.ai/release/docs/how-to/runner-configuration-templates).

#### Runner Token Expiry Handling[](https://docs.digital.ai#runner-token-expiry-handling)

Runners now receive the license token expiry date during registration with Release. This lets a Runner monitor its own token status and transition to a controlled degraded state when the token expires, instead of failing abruptly. As the expiry date approaches, the Runner logs a warning 24 hours and again 12 hours before the token expires.

For more information, see [Token Expiry Handling](https://docs.digital.ai/release/docs/how-to/release-remote-runner-lifecycle#token-expiry-handling).

#### Runner Capability Name Validation[](https://docs.digital.ai#runner-capability-name-validation)

Release now validates capability names when you add them to a runner. A capability name can contain letters, numbers, and hyphens (`-`

), such as `prod`

, `k8s`

, or `remote-script`

. Release removes surrounding spaces when you add a capability, and rejects a name that contains any other character.

For more information, see [Runner Capabilities](https://docs.digital.ai/release/docs/how-to/release-remote-runner-overview#runner-capabilities).

### System Settings Search[](https://docs.digital.ai#system-settings-search)

Release administrators can now search across System settings to locate a specific setting without browsing each section. Search is available in the General, Release and Triggers, Tasks, Reports, AI settings, Advanced, and Experimental settings sections.

For more information, see [System Settings Search](https://docs.digital.ai/release/docs/concept/system-settings#search-system-settings).

## Bug Fixes[](https://docs.digital.ai#bug-fixes)

This release includes the following bug fixes, grouped by patch version:

### 26.3.3[](https://docs.digital.ai#2633)

- D-44116 – Fixed an issue where list box variables that use the Applications or Environments value provider showed no values when the template's Run As user or Run As password was missing. Release now displays a missing credentials message in this case.
- D-43688 – Fixed an issue where, with security caching turned off, users who receive their roles through OIDC claims got an "Access Denied" error or could not complete or reassign tasks, even though they had the required permissions.
- D-43999 – Fixed an issue where actions on a
**Mark Tracked Items**task failed with a duplicate key error after a folder containing running releases and deliveries was moved. - D-44287 – Fixed an issue where running the
`install-service.sh`

or`uninstall-service.sh`

script with JDK 25 failed with an "Unsupported class file major version 69" error. For more information, see[Known Issues in 26.3.0 to 26.3.2](https://docs.digital.ai#known-issues-in-2630-to-2632). - S-138040 – Fixed an issue where stale Server-Sent Events (SSE) connections, such as connections left open by a misconfigured load balancer, accumulated and caused file handle and memory leaks. Release now sends a heartbeat every 15 minutes, set by
`xl.features.sse.heartbeat-interval`

, to detect and remove dead connections. You can also set`xl.features.sse.max-sink-age`

to terminate connections older than a given age. For more information, see[Server-Sent Events](https://docs.digital.ai/release/docs/concept/xl-release-conf-settings#server-sent-events). - S-139219 - Fixed
[CVE-2026-75140](https://www.cve.org/CVERecord?id=CVE-2026-75140),[CVE-2026-44249](https://www.cve.org/CVERecord?id=CVE-2026-44249),[CVE-2026-45416](https://www.cve.org/CVERecord?id=CVE-2026-45416),[CVE-2026-50010](https://www.cve.org/CVERecord?id=CVE-2026-50010),[CVE-2026-45205](https://www.cve.org/CVERecord?id=CVE-2026-45205),[CVE-2026-89407](https://www.cve.org/CVERecord?id=CVE-2026-89407),[CVE-2026-89425](https://www.cve.org/CVERecord?id=CVE-2026-89425),[CVE-2026-68497](https://www.cve.org/CVERecord?id=CVE-2026-68497),[CVE-2026-91776](https://www.cve.org/CVERecord?id=CVE-2026-91776),[CVE-2026-91777](https://www.cve.org/CVERecord?id=CVE-2026-91777),[CVE-2026-19032](https://www.cve.org/CVERecord?id=CVE-2026-19032),[CVE-2026-54515](https://www.cve.org/CVERecord?id=CVE-2026-54515),[CVE-2026-59889](https://www.cve.org/CVERecord?id=CVE-2026-59889),[CVE-2026-77310](https://www.cve.org/CVERecord?id=CVE-2026-77310),[CVE-2026-83557](https://www.cve.org/CVERecord?id=CVE-2026-83557),[CVE-2026-106451](https://www.cve.org/CVERecord?id=CVE-2026-106451),[CVE-2026-106450](https://www.cve.org/CVERecord?id=CVE-2026-106450),[CVE-2026-106452](https://www.cve.org/CVERecord?id=CVE-2026-106452),[CVE-2026-106453](https://www.cve.org/CVERecord?id=CVE-2026-106453),[CVE-2026-59949](https://www.cve.org/CVERecord?id=CVE-2026-59949),[CVE-2026-102554](https://www.cve.org/CVERecord?id=CVE-2026-102554)vulnerabilities.

### 26.3.2[](https://docs.digital.ai#2632)

- D-43625 – Fixed an issue where releases created from a template through the template API in an external call, such as a REST endpoint added by a custom plugin, failed because the tenant ID was not set. The tenant ID is now set by default.
- D-43738 – Fixed an issue where a trigger that failed repeatedly caused a sustained spike in database utilization and slowed down Release. The check that disables a trigger after consecutive failures now runs efficiently, even with a large activity log.

### 26.3.1[](https://docs.digital.ai#2631)

- D-43989 – Fixed an issue on fresh installations where non-admin users could not edit Jython scripts in script tasks. The
**Create and Edit Scripts**permission, which is granted by default when no role has it explicitly assigned, was missing from the permission set loaded at login. - D-43394 – Fixed an issue where output properties larger than the configured maximum size were silently truncated, allowing the task to complete successfully. The task can now be configured to fail instead when truncation occurs.

### 26.3.0[](https://docs.digital.ai#2630)

- D-42858 – Fixed an issue where custom health check groups, such as readiness and liveness, defined in
`xl-release.conf`

prevented the Release server from starting. This affected multi-datacenter setups that use these endpoints for load balancer and failover checks. - D-42858 – Fixed an issue where generating a support package on a cluster node with stopped services failed with an error.
