# Privacy policy

This policy explains what data the bsFusion add-in, its website (bsfusion.docs.polosab.com) and its support channels collect, why, who else receives it, how long it is kept, and how you can have it deleted. It applies to everyone who buys, downloads, installs or uses bsFusion, visits the website or contacts support.

## Who is responsible

Polos AB (organization number 559507-8485, Sandbacksgatan 2, 553 12 Jönköping, Sweden; polosab.com) is the data controller for the data described here. Contact: [support@polosab.com](mailto:support@polosab.com), with "Privacy" in the subject.

## The add-in

### What stays on your computer

bsFusion keeps its own data in your user folder, `%APPDATA%\bsFusion` (you can move it in Settings):

| Data | What it holds |
|---|---|
| Settings (`settings.json`) | Your choices and the folders bsFusion uses (including the update notice you dismissed). It also records that you accepted the terms and the report agreement: the version, the time, and your Autodesk user ID (an internal ID from Fusion, not your name or email). |
| License state (`license.json`) | The time bsFusion first ran and the time the license was last confirmed, so it keeps working offline. No user ID. Test versions also keep the time of their last run (`tester.json`), to enforce their expiry date. |
| Log files (`logs`) | One file per Fusion start, at most 30 kept (1 MB each); older ones are deleted. They record what bsFusion did and any errors. They can contain file paths on your computer (which can include your Windows user name), machine IDs and serial numbers, setup names and tool data. Errors only, unless you raise the log level in Settings. |
| Machines (`machines`, `sources`, `cache`) | The machines you import from your machine backups: their tool and machine data, and the post settings you chose (`post_settings.json`). `cache` is generated and can be deleted at any time. |
| Import logs (`imports`) | What each import brought in, kept and skipped. |
| Posted programs (`iso-out`) | The programs bsFusion posted, each kept under its own dated name, so a run can be compared with another. They can be included in a report. |
| Machine database recording | Off by default. When you turn it on, every change in your machine controller's database is recorded to a file in `logs` (pruned like the logs) while the controller runs, to diagnose a problem. |

bsFusion also writes, when you ask it to, into:

- **Autodesk Fusion's own local folders**: its post processor library (the bsFusion post) and its CAM machine folder (your machines), and Fusion's tool and machine libraries.
- **Your Fusion projects**: bsFusion creates the projects "Assets" and "bsFusion-samples" in your own Fusion hub and saves the tool, machine and sample documents it makes there. It also keeps its settings for a design (the worktable layout, program and post settings, origins) inside that design. Fusion stores these as it stores all your work (see "Fusion and Autodesk").
- **Your machine controller's data** on the same computer (its tool and machine data), through the running controller or, when it is not running, its data files.
- **Your programs folder** (`Documents\bsFusion programs` by default) when you export a program, and temporary folders while it posts a program.

None of this is sent to Polos AB.

### Reports

When you create a report for support (Views menu, "Report a problem"), you first accept a short agreement. bsFusion then builds one zip file with: the day's log files, the selected machine's files from its data folder, the last posted program (ISO and machining plan), a backup of the machine's current tool and machine data from the running controller software, and a readme with the add-in's version and the time. It saves the zip where you choose. bsFusion does not send it anywhere: it stays on your computer unless you send it. Read it before you send it - it can contain serial numbers and file paths.

### What is sent

bsFusion makes these internet requests, and no others:

| Request | When | What is sent | To |
|---|---|---|---|
| Update check | Each time bsFusion starts | An anonymous request for the newest release of the public bsFusion repository. No user ID, no account, no machine data: only what any web request carries (your IP address). Times out after 5 seconds; if it fails, nothing is shown. | GitHub (api.github.com), under GitHub's privacy statement |
| License check | **Not active yet** (see below) | Your Autodesk user ID and bsFusion's app ID | Autodesk App Store's entitlement service |

If a newer release exists, bsFusion shows a notice with a link to the shop. Nothing is opened until you click the link; the same goes for the repository link in the About window. After that you are on that website, under its own privacy statement.

**License check.** The license check is not fully implemented. In the current version bsFusion has no App Store app ID yet, so it does not contact the entitlement service and your Autodesk user ID stays on your computer. When the check is switched on, bsFusion will send your Autodesk user ID and its app ID once at start to Autodesk's entitlement service (10-second timeout) and keep the result on your computer, so it works offline for up to 14 days. This policy will be updated, and the change announced in the changelog, before that happens.

bsFusion sends no usage statistics, no crash reports, no files and no machine data. Its windows load no content from the internet. Its communication with your machine controller software stays inside your computer.

The test versions' installers (not the App Store version) download Microsoft's .NET Desktop Runtime from Microsoft when it is missing on the computer.

### Fusion and Autodesk

What you make in Fusion with bsFusion (setups, tool libraries, machines, documents, the projects above) is stored by Fusion as Fusion stores all your work, under [Autodesk's privacy statement](https://www.autodesk.com/company/legal-notices-trademarks/privacy-statement). Polos AB has no access to it.

### Removing it

Uninstalling bsFusion removes the add-in's program files. Your data stays until you delete it:

- `%APPDATA%\bsFusion` (or the data folder you chose in Settings) - settings, logs, machines, imports, posted programs, the license state;
- the bsFusion post and machines in Fusion's post library and CAM machine folder, and the bsFusion tool and machine libraries in Fusion;
- the "Assets" and "bsFusion-samples" projects in your Fusion hub;
- programs you exported to `Documents\bsFusion programs`;
- reports you saved.

## Buying bsFusion

bsFusion is sold through the Autodesk App Store and through Polos AB's own shop at shop.polosab.com. In the Autodesk App Store, Autodesk and its payment provider handle the purchase and the payment data under their own privacy statements. In the shop, Polos AB takes the order, and the shop's payment provider handles the payment and the payment data under its own privacy statement. Polos AB keeps what it needs to deliver and support the license: the buyer's name, email address, the purchase and its billing period, and its payment status.

This data is used to deliver the license, to keep the subscription status, to answer support requests, to keep accounts as the law requires (bookkeeping), and to act against misuse of the license (see the [terms](/terms/)).

## The website

The website is hosted by GitHub Pages. GitHub logs the visitors' IP addresses for security and operation, under [GitHub's privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement). The site's icons are loaded from the jsDelivr network, which receives your IP address when it sends them.

The website sets no cookies and uses no analytics, advertising or tracking. If you pick light or dark mode, that choice is kept in your own browser only (local storage) and never sent anywhere.

## Support

- **GitHub issues and discussions** are public. What you post there can be read by anyone and is kept by GitHub under its privacy statement. Never post machine backups, serial numbers, customer or company data there - nor a bsFusion report.
- **Email to support@polosab.com** is received in Microsoft 365, under [Microsoft's privacy statement](https://privacy.microsoft.com/privacystatement). It is used only to answer you. Files you send (for example a report, or a machine backup to build a machine model on request) are used only for that request.

## Third parties

Polos AB shares personal data only with the services named above (Autodesk, the shop's payment provider, GitHub, jsDelivr, Microsoft), each for the purpose named, and with authorities where the law requires it. Polos AB does not sell personal data and does not use it for advertising. These services are bound by their own privacy statements, which protect the data at least as well as this policy.

## Legal basis

Under the GDPR, Polos AB processes the data above because it is needed to deliver the license and support you bought (contract), to keep accounts (legal obligation), and to protect the product against misuse and keep the website secure (legitimate interest).

## How long data is kept

| Data | Kept |
|---|---|
| Purchase and payment records | As long as Swedish bookkeeping law requires (7 years) |
| License and subscription data | While the license or subscription runs, then 12 months |
| Support emails and files sent to support | Until the request is solved, then up to 12 months; machine backups are deleted when the requested model is delivered |
| bsFusion's log files on your computer | The newest 30 files; older ones are deleted automatically |
| Update check | Nothing is kept by bsFusion; GitHub's own logs apply |
| Other data on your computer and in your Fusion hub | Until you delete it (see "Removing it"). Deleting the data folder removes everything bsFusion keeps itself |

## Your rights

You can ask Polos AB for a copy of your personal data, have it corrected or deleted, restrict or object to its use, and get it in a portable form. Where data is used with your consent, you can withdraw that consent at any time. Write to [support@polosab.com](mailto:support@polosab.com) with "Privacy" in the subject; you get an answer within 30 days. Data needed for bookkeeping is kept as long as the law requires, even after a deletion request.

You can also complain to the Swedish data protection authority, [IMY (Integritetsskyddsmyndigheten)](https://www.imy.se).

## Changes

Polos AB may update this policy. The current version is always at [bsfusion.docs.polosab.com/privacy](https://bsfusion.docs.polosab.com/privacy/). A change that affects how bsFusion handles your data is also announced in the [changelog](/changelog/).
