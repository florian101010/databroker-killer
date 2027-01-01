<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/readme/kopf.svg#still">
  <img src="docs/assets/readme/kopf.svg" width="100%" alt="Databroker-Killer. A paper plane takes off from a yellow mailbox and hits a data broker's tower. The windows representing personal records go dark.">
</picture>
</p>

<h1 align="center">Databroker-Killer</h1>

<p align="center">
  <a href="README.md"><img src="docs/assets/readme/sprache-de.svg" height="36" alt="Auf Deutsch lesen"></a>
  <img src="docs/assets/readme/sprache-en-aktiv.svg" height="36" alt="English, current page">
</p>

<p align="center">
  <strong>Get your data out of the hands of address dealers and data brokers.</strong><br>
  A skill for Claude. It drafts the erasure requests in your Gmail, reads the replies,<br>
  keeps track of the deadlines and does not fall for excuses.
</p>

<p align="center">
  <a href="#getting-started"><strong>Getting started</strong></a> · <a href="#everything-stays-in-claude-and-your-gmail">Trust</a> · <a href="#editions">Editions</a> · <a href="#how-it-works">How it works</a> · <a href="#compared-with-other-projects">Comparison</a> · <a href="docs/reviews.md">Reviews (German)</a>
</p>

<p align="center">
  <a href="https://github.com/florian101010/databroker-killer/actions/workflows/pruefen.yml"><img src="https://github.com/florian101010/databroker-killer/actions/workflows/pruefen.yml/badge.svg?branch=main" alt="Checks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-a6e3a1?style=flat-square" alt="MIT License"></a>
</p>

> **Is this for you?** The skill is made for people living in Germany. You can talk to Claude in English. Letters to
> German firms are in German, letters to international contact databases are in English.

## One sentence is enough

> Get the big German address dealers to erase my data.

You pick the **top 20** (recommended), the **top 10** or **every firm that fits you**. Claude shows you every letter and
the full list of recipients, and then asks once for your yes to all of them. Before that, no message goes to any firm or
authority.

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/readme/en/freigabe.svg#still">
  <img src="docs/assets/readme/en/freigabe.svg" width="100%" alt="Nothing is sent without your yes. Drafts wait until you approve them.">
</picture>
</p>

Not sure where to start? Write “Databroker-Killer, what can you do?” and Claude asks what you want to achieve. There are no
commands to remember.

| You say | What happens |
|---|---|
| **New junk mail**<br>“Where did they get my address?” | An access request to the address source named in the letter. You can have your data erased afterwards if you like. |
| **Checking progress**<br>“Who has really erased my data?” | A table with ✅, ⏳ or ⚠️, the deadline and the next step for each firm. “Request received” does not count as erased. |
| **SCHUFA and CRIF**<br>“What do they have on me?” | A free copy of your data instead of an erasure letter, because credit agencies rarely have to erase. |
| **No reply**<br>“They are not answering.” | A reminder after the deadline, then a finished complaint to the data protection authority in charge. |

## Everything stays in Claude and your Gmail

The skill is a set of written instructions that Claude reads. It uses the Gmail connector that you connect in Claude yourself
or already have. No other service gets to see your mailbox.

| Question | Answer |
|---|---|
| **Who can access my mailbox?** | Claude, through Claude's own Gmail connector. The skill has no access of its own, and no other service is added. |
| **What happens in my mailbox?** | Claude searches for matching mails, creates drafts and sets the labels under `Databroker`. Only what you approve is sent. Your mails are not deleted, moved or forwarded. |
| **Do I have to install anything or enter a password?** | No. No program, no server, no mail password. You only upload the skill to Claude. |
| **Do the authors of this project learn anything?** | No. The skill does not report back and contains no analytics. |
| **What does Anthropic store?** | What Claude reads from your mails is part of the chat. If you delete the chat, it is deleted too, according to Anthropic ([Anthropic on Gmail](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)). Your privacy settings in Claude apply. If [memory](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context) is on there, Claude may summarise parts of the chat. For sensitive requests, turn it off first. |
| **Can I check for myself?** | Yes, every line is open in [`databroker-killer/`](databroker-killer). Only some test cases contain a small script that copies their sample file. It does not belong in the ZIP. |

You can disconnect the Gmail connector in Claude at any time. Without it, the skill gives you the letters as text and you
paste replies yourself. Black out access codes, ID numbers and other people's data first, because the chat is stored.

## Getting started

You need Claude with code execution turned on (“Settings” > “Capabilities”). Gmail is recommended, but not required.

1. **Download.** Get the ready-made [`databroker-killer.zip`](https://github.com/florian101010/databroker-killer/releases/latest/download/databroker-killer.zip).
   Do not unpack it. You can also pack it yourself: `zip -r databroker-killer.zip databroker-killer -x '*/evals/*'`
2. **Upload.** In Claude, “Plugins” > “Add” > “Upload plugin”. If your sidebar still shows “Customize”, go there to
   “Skills” > “+” > “Create skill” > “Upload a skill” ([guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).
3. **Connect Gmail.** As a connector in Claude. Without Gmail you get the letters as text. The skill asks before every
   send. If you want Claude to enforce that as well, set sending to “Always ask” under “Permissions” of the connector and
   do not use Auto mode. Not every account has this setting.
   **The coloured labels** need a permission of their own. If it is already there, you do not have to do anything. Only if
   Claude reports that it is missing, disconnect Gmail in Claude, connect it again and tick all permissions at Google. Or
   carry on without labels, the requests work just the same.
4. **Start** with the sentence above. If Claude does not react to it, check in the same list that the skill is switched
   on, and name it: “Use Databroker-Killer.”

**Later, if you like:** a Gmail filter that marks replies right away. You can only set it up on a computer, once per
mailbox ([guide, German](databroker-killer/references/gmail-labels.md#filter-einrichten-einmal-je-gmail-konto-am-computer)).
Without it, Claude finds the replies as soon as you ask for an update.

## How it works

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/readme/en/postfach.svg#still">
  <img src="docs/assets/readme/en/postfach.svg" width="100%" alt="Every reply gets sorted. Mails are labelled Waiting, Your turn, Done or Complaint.">
</picture>
</p>

Every request carries a reference such as `DABRO-DE-7K2MPA`. It connects replies to requests, even when the firm writes from
a different system. In Gmail the label shows the status. The picture above translates the
labels. In your mailbox they have German names:

| Label in Gmail | Meaning |
|---|---|
| `Databroker/Wartet` | **Waiting.** Sent, it is the firm's turn. |
| `Databroker/Du bist dran` | **Your turn.** You need to decide or do something. |
| `Databroker/Beschwerde` | **Complaint** prepared or filed. |
| `Databroker/Erledigt` | **Done.** Explicitly confirmed, or no data held. |

The filter sets the label `Databroker` right away. Claude sets the status when the skill runs.

## Editions

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/readme/en/editionen.svg#still">
  <img src="docs/assets/readme/en/editionen.svg" width="100%" alt="One workflow, three editions. Germany, Europe and US.">
</picture>
</p>

| Edition | Status | Contains |
|---|---|---|
| **Germany** | complete, first real requests sent, replies pending | [Firms](databroker-killer/editionen/de/firmen.md), [letters](databroker-killer/editionen/de/briefe.md), [law](databroker-killer/editionen/de/recht.md), [authorities](databroker-killer/editionen/de/behoerden.md) |
| **Europe** | basics | [Contact databases](databroker-killer/editionen/eu/kontaktdatenbanken.md) such as Apollo or Lusha, English letters |
| **US** | planned | [How to add an edition](databroker-killer/references/neue-edition.md) |

All editions live in one skill. That way every rule exists only once, and Claude reads only what it needs.

## What is in this repo

The skill and its documentation are written in German.

| Path | Content |
|---|---|
| [`databroker-killer/`](databroker-killer) | The skill. Only this folder goes into the ZIP. |
| [`databroker-killer/SKILL.md`](databroker-killer/SKILL.md) | Workflow and ground rules, the same for every country |
| [`databroker-killer/references/`](databroker-killer/references) | Labels, sorting replies, new editions |
| [`databroker-killer/evals/`](databroker-killer/evals) | Test cases with made-up mailboxes |
| [`docs/reviews.md`](docs/reviews.md) | What was checked, what changed, what is still open |
| [`scripts/pruefen.py`](scripts/pruefen.py) | Checks links, tables, recipients and the filter. [`test_pruefen.py`](scripts/test_pruefen.py) checks the checker with planted errors. Both run on every pull request |
| [`scripts/grafiken.py`](scripts/grafiken.py) | Generates the graphics on this page, in German and English |
| [`AGENTS.md`](AGENTS.md) | Rules for Claude, Codex and everyone else working here |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to help, for example by reporting an outdated address |
| [`SECURITY.md`](SECURITY.md) | Privacy and security: how to report something in confidence |
| [`CHANGELOG.md`](CHANGELOG.md) | What changes with each version |

Addresses, names and the status of requests do not belong in this repo. The skill keeps no status file of its own. It reads
the status from your mailbox and shows it in the chat.

## Compared with other projects

As of 31 December 2026. Source code and documentation were read, nothing was installed or run.

<details>
<summary><strong>Five projects, what was adopted and what is different on purpose</strong></summary>

| Project | How it works | Adopted | Different on purpose |
|---|---|---|---|
| [Drop It for Home Assistant](https://github.com/nadeo360/friedafetch-dropit) (MIT) | Integration with its own mail access, 802 firms in a standard run, sends reminders by itself | Reference in the subject, a receipt does not count as a reply, daily limit | Small waves, reminders only as drafts |
| [Unbroker](https://github.com/NousResearch/hermes-agent/tree/main/optional-skills/security/unbroker) | Agent skill, mostly fills in US forms in the browser | Consent first, fixed recipient, done only with proof, one list for manual work, blocking instead of erasure alone | No browser, no US focus |
| [Delistd](https://github.com/drumandbytes/delistd) (MIT) | Standalone program with IMAP and a large verified list of firms, focus on the EU | Check date and source per address, authenticity of replies, credit agencies handled separately | No program, no mail password |
| [f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers) (MIT) | Program that sends and tracks requests in bulk | Reviewed German letter as a basis, answers to excuses, check dates of the firms | No bulk sending |
| [data-broker-opt-out-skill](https://github.com/ghostayame/data-broker-opt-out-skill) (MIT) | Claude skill with Chrome and mail, USA | One approval for the text and the full list of recipients, check sent mail first | GDPR instead of US law |

</details>

**Is doing it by hand worth it?** In 2024, Consumer Reports tested paid removal services for four months. Together they
removed 35% of the entries, while manual opt-outs removed 70% within one week
([report](https://advocacy.consumerreports.org/press_release/consumer-reports-evaluation-of-people-search-site-removal-services-finds-that-they-are-largely-ineffective/)).
The test covered US people search sites, so the result does not carry over directly to German address dealers.

## If something goes wrong

<details>
<summary><strong>A reply does not show up</strong></summary>

Search Gmail yourself for `in:spam DABRO`. The connector cannot see the spam folder. If you find something, do not click
anything and send Claude a screenshot with the sender's address. Claude tells you whether you can move the mail out. Claude finds replies without a reference
through the firm's domain as soon as you ask for an update.

</details>

<details>
<summary><strong>A firm asks for your ID</strong></summary>

Do not send it right away. Claude drafts a reply that asks for the specific reason. If the firm has reasonable doubts, it may
ask for more details, and then you decide.

</details>

<details>
<summary><strong>A mail puts you under pressure or asks for money</strong></summary>

Do not click anything. The skill treats such mails as suspicious, even if they contain your reference.

</details>

## Limits

- This is not legal advice.
- Of 48 recipients in Germany, 45 are confirmed on a page of the firm (as of 1 January 2027). The others are marked in
  the list. The skill compares every address before sending.
- Replies without a reference and without the firm's name can be missed by the search. You have to add letters that arrive
  by post yourself.
- If a firm only offers a form, Claude writes to the address in its legal notice. If there is none or the form is safer, you
  fill it in yourself. Claude collects these firms in a list.
- Searching, drafts, sending and labels have been tried on a real Gmail mailbox. The filter and real replies from firms
  have not.

## Sources and licenses

Firms and authorities come from [datenanfragen/data](https://github.com/datenanfragen/data) (CC0), cross-checked with
[Delistd](https://github.com/drumandbytes/delistd) and [f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers).
The German erasure letter is our own shortened version with ideas and some wording from
[german-letter-review.md](https://github.com/gary23w/f-ck_data_brokers/blob/main/docs/german-letter-review.md). The license
texts are in [THIRD-PARTY.md](databroker-killer/THIRD-PARTY.md). Everything original in this repo is available under
the [MIT License](LICENSE).

<p align="center">
  <a href="#editions"><img src="https://img.shields.io/badge/Germany_Edition-cba6f7?style=flat-square" alt="Germany Edition"></a>
  <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview"><img src="https://img.shields.io/badge/Claude_Skill-89dceb?style=flat-square" alt="Claude Skill"></a>
  <a href="https://catppuccin.com/"><img src="https://img.shields.io/badge/Catppuccin_Mocha-f5c2e7?style=flat-square" alt="Catppuccin Mocha"></a>
</p>
