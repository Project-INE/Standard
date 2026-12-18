# Project INE Standard v2.0
## Release and Operating Guide

[Start here](Start-Here.md) · [Setup](Quick-Start.md) · [Feedback privacy](Player-Feedback-Guide.md) · [Responsible Use and Narrative Publication](Responsible-Use-and-Narrative-Publication.md)

Public Test 1 is a prerelease for community evaluation. Engine version and receipt schema are both 2.0. Existing stories on the same Standard 2.0 runtime need no migration.

This guide covers the frozen Standard v2.0 runtime with the mandatory initial checkpoint and persistent chapter and volume organization. Start with the [Quick Start](Quick-Start.md) if you want to begin a story now. Use this guide for detailed procedures and the [Player Feedback Guide](Player-Feedback-Guide.md) to report your experience.

### In this guide

- [Licensing and player narratives](#licensing-and-player-narratives)
- [What you play](#what-you-play)
- [Set up a story project](#set-up-a-story-project)
- [Create a story](#create-a-story)
- [Play the novel](#play-the-novel)
- [Use independent randomization](#use-independent-randomization)
- [Save and store checkpoints](#save-and-store-checkpoints)
- [Resume a story](#resume-a-story)
- [Migrate a story](#migrate-a-story)
- [Troubleshoot](#troubleshoot)
- [Know the limits](#know-the-limits)
- [Give player feedback](#give-player-feedback)

## Licensing and player narratives

CC BY 4.0 covers the five runtime documents and the accompanying documentation. MIT covers the optional utility, its software tests and its machine-readable example input. The respective licenses permit commercial use, modification and redistribution under their terms. Keep the supplied attribution and identify changes when sharing CC BY material. Retain the MIT copyright and permission notices when sharing copies or substantial portions of the software. Credit for use of INE does not imply endorsement of a modified version.

INE imposes no additional attribution, royalty, publication or licensing requirements on your stories, campaigns or manuscripts. You can keep them private or choose how to release them. INE does not require that you publish them under CC BY 4.0 or MIT. Copyright eligibility, model-provider terms and third-party rights are separate. See the [package licenses](LICENSE.md) for the full scope and legal texts.

When sharing substantial AI-generated prose publicly, please disclose the role of AI, credit Project INE where practicable and describe your contributions accurately. This request is voluntary. Private play requires no disclosure. See [Responsible Use and Narrative Publication](Responsible-Use-and-Narrative-Publication.md).

## What you play

Project INE Standard uses a large language model (LLM), a form of artificial intelligence, to narrate a story in ordinary Chat within a ChatGPT Project. You play the protagonist. You decide what they voluntarily do and say, and what they think, feel, believe, or intend. The narrator writes the setting and its inhabitants, resolves your attempts, and writes the resulting passage. Other characters may disagree with you, misunderstand you, act offstage, or pursue priorities of their own. The story can take unexpected directions.

Use the story conversation for setup and play. Mark administrative requests with plain language such as “Out of story” when the intent could be ambiguous. Saving, checking a file, correcting canon, and migrating are administrative requests. They should leave the fictional moment and any pending choice in place.

## Set up a story project

### Account and platform

Use a signed-in ChatGPT account that can create Projects, select **Project-only memory**, edit **Project Instructions**, and upload and reopen **Sources**. The complete file workflow also needs a way to receive or manually save both checkpoint records and enough source slots to keep a full pair. Acceptance used the signed-in ChatGPT web interface in Work’s in-app browser on Windows, on a personal Plus account, with GPT-6.2 set to Medium in the observed trials. Use the model and settings available to you and expect behavior to vary. Ordinary manual play uses ChatGPT. Work and a local Python installation are optional assistance for specific tasks.

Project features, rates and uploads vary by account and workspace. The documented Free limit of five files per project leaves too little room for the four guide uploads plus both records of even one complete checkpoint. Retaining the previous complete pair while verifying its replacement takes eight source slots including the guides. Keep separate local backups and use a configuration with enough source capacity for the demonstrated project-storage workflow. End-to-end Standard compatibility on Free accounts, mobile platforms, and managed workspace settings has not been established. [OpenAI Projects help](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

Check the model picker inside the story Project. With Project-only memory, some tools and reasoning levels can be unavailable even when they appear outside the Project. Use an available setting for ordinary written play and the documented fallback when attachments or native randomization are unavailable.

The package is free. Play uses your own ChatGPT account and its plan, model availability, usage allowances and upload limits. Available tools and reasoning levels can differ in Project-only memory. Check the picker inside the story Project before you start. ChatGPT may limit access during a session. Keep local backups so you can resume later.

### Find Projects on the web

Open ordinary Chat. Move over Projects in the expanded sidebar and choose the plus beside it. Give the story a name, open Default memory, choose Project-only memory and create the Project. Inside it, the three dots next to Share open Project settings. Save appears after editing. Under Sources use Add sources and Upload. In Chats, send your first story request in the field showing this Project’s name.

For eligible existing Projects, open Project settings, choose Memory, Project-only and Save. Reopen to check. Changes may take a few hours. Retain the Project and its existing files. Shared Projects stay project-only. If personal settings show Enable memory, memory must be enabled. With separate controls, check Reference saved memories and Reference chat history. Enterprise uses saved memories and workspace memory. Managed workspaces must permit memory. Review account-wide effects before changing preferences.

The December 2026 web walkthrough confirmed creation, selection, editing, saving, guide uploads and previews, written play, checkpoint storage and same-Project return on a personal Plus account. It did not measure propagation time or test the native desktop and mobile apps. Project-only settings in this session indicated Work mode was unavailable inside the Project. References below to authorized Work assistance mean a separate browser task where available. No Work session or local Python installation is needed for ordinary manual play.

### Manual installation

1. Use the five files in this package’s Runtime folder. Keep the master template for reference and make a fresh project for each novel. Choose **Project-only memory** when creating it and confirm the setting in Project settings. Chats within that project may share story context. Give each unrelated story a separate project.
2. Open **Project settings** and paste the complete contents of `Project-Instructions-2.0.txt` into **Instructions**. Save, reopen the settings, and check that the text is intact. This is the governing component.
3. Open **Sources** and upload these four separate files. Keep their original names.

   - `Story-Creation-Guide.txt`
   - `Narrative-Craft-Guide.txt`
   - `World-Simulation-Guide.txt`
   - `Continuity-and-Persistence-Guide.txt`

4. Reopen all four in Sources and verify that they are readable, complete, and from the same runtime. The five files declare Version 2.0. Earlier Standard revisions use the same label. For an exact match, compare them with the [package checksums](SHA256SUMS.txt) or ask Work to do it. Keep previous engine revisions, experimental materials, and other stories’ records out of the new story project.
5. Open a chat inside that project and give the narrator your story request. For an existing novel, add its verified records and follow [Resume a story](#resume-a-story).

[Frozen Project Instructions](Runtime/Project-Instructions-2.0.txt) · [Package checksums](SHA256SUMS.txt)

### Work-assisted installation

From a separate Work task, specify the frozen runtime, the name of the new story project, and permission to create and configure it. Work can use a signed-in, authorized browser to create the project, paste Instructions, upload the four guides, reopen them, and report the actual memory mode and source inventory. Tell Work whether you want a clean project ready for your first turn or whether it may submit a particular setup request for you. Start ordinary narration in the story’s ChatGPT project.

The browser workflow was demonstrated without the player manually moving the files. Work needs access to the correct account and the approved files, and may need you to complete sign-in or grant access. If assisted provisioning is unavailable, use the manual steps above.

## Create a story

Name a mode or just describe what you want. You can fix some choices, delegate others, leave details deliberately open, or work through a few choices together.

| Mode | Use it when | Example request |
| --- | --- | --- |
| **Freeform** | You have an idea ready to describe. | “Freeform. I’m a ceramics apprentice in a coastal town. Use first person, past tense. Choose the town and open on my first day.” |
| **Guided** | You want help shaping the setup. | “Guided. Let’s develop a quiet science-fiction story. Ask me about the protagonist and setting first.” |
| **Surprise Me** | You want the narrator to develop a concept within your requirements. | “Surprise Me. Keep it contemporary and realistic. Choose the setup and begin.” |
| **Randomized Surprise Me** | You want independent draws for some or all delegated foundations. | “Randomized Surprise Me. Keep historical fiction fixed. Independently draw only the environment, then wait so we can choose the other details together.” |

You can supply a genre, premise, setting, identity, background, opening activity, and content boundaries. Choose literary presentation separately. Person controls who narrates. Tense sets past or present. Distance controls how closely the prose stays with the protagonist. Voice sets the texture and rhythm. The default disclosure stays within what the protagonist can perceive or know. Authorize wider viewpoints or dramatic irony if you want them.

Experience preferences include tone, content limits, consequence severity, mortality protection, world bias, pacing, and how much worldbuilding is established up front. These are independent. You can request meaningful setbacks while protecting the protagonist from death. You can also say “Use the ordinary defaults.” Those defaults include moderate consequences and pacing, limited mortality protection, neutral world bias, discovery-first worldbuilding, restrained non-graphic content, and limited disclosure. Ask for a brief configuration review if some choices matter and you want to check them before the opening.

Use **“Finalize the setup and begin now”** to authorize the opening. Use **“Finalize the setup, but wait to begin”** when development is complete and you want to stop before prose. Use **“Keep this in setup and wait for my next decision”** when important choices are still open. Finalized setups automatically call for checkpoint 001. With immediate commencement it follows the opening’s first natural interaction point. With postponed commencement it records the finished setup before any scene. Starting that story later should reuse the existing 001 rather than generate another.

## Play the novel

Write in your own words. You can use first-person actions, quoted dialogue, plain directions, or a mixture. A thought you supply belongs to the protagonist and stays private unless you also authorize expressing it. If you want suggestions, ask. You can always choose something else.

> I take the envelope from the desk, turn it over, and ask, “When did this arrive?” I keep my suspicion to myself.

Describe an attempt and let the narrator determine what happens. An action may work, partly work, fail, or have lasting effects. The narrator can describe incidental movements naturally entailed by your action and involuntary effects. You retain decisions to accept an offer, make a promise, reveal a secret, take a substantially different risk, or pursue a new goal. An unanswered NPC request stays pending unless your contribution resolves it. You can decline offers, spend time on ordinary activities, and explore a different direction.

For a sequence or time skip, state where narration starts, which actions it should cover, and the stopping point. Distinguish events you want narrated from events already completed. If an interruption leaves the remaining authorized actions possible, the narrator can complete them while keeping an unrelated request unanswered. A genuine interruption, failure, or required new decision can change what happens.

> Show me checking the ground-floor windows, then returning the keys to the desk. Stop when I set down the keys. If the caretaker asks for help, leave my answer pending.

> Out of story, skip to tomorrow at 08:00 after the shop opens. Leave my evening plans unspecified. Start with Mara’s first question and stop before I answer.

### Chapters, parts, and volumes

Divisions and titles are optional. You can keep continuous, unnumbered prose, use titled parts, or adopt numbered chapters and volumes. Say how headings should look, where they appear, and whether chapter numbering continues across volumes or restarts. Ordinary replies and saves stay in the current division. Chapter transitions should follow an appropriate, authorized transition. They do not require a dramatic ending or a new action from the protagonist.

> Use Roman-numbered volume headings and Arabic-numbered chapter headings. Keep chapter numbers continuous across volumes. Show headings at the start of each division. We’re beginning Volume II, Chapter 9.

Story State tracks the applicable divisions, titles, headings, numbering convention, and which division is active. The checkpoint counter is separate. A save during Chapter 9 can be checkpoint 002. If the current position is missing on recovery, provide the missing number or title when the narrator needs it.


## Use independent randomization

### What the narrator can draw

With Randomized Surprise Me, specify what is fixed and what the narrator may draw. Leave any other choices for discussion or deliberately open. A fixed choice takes precedence over a draw. A partial requirement, such as an age range or a historical constraint, narrows the eligible pool. An unusual combination may be valid. The narrator should keep compatible options, explain material filters in the receipt, and build a coherent story from the selections. Ordinary Surprise Me instead uses the narrator’s creative judgment.

### Native execution and receipts

When an execution tool is available in the story chat, the runtime directs it to make the draws, validate them, write the original JSON receipt from those results, and report the filename, SHA-256 digest, and selected dimensions, indices, and values. The receipt uses schema 2.0. It records which of the thirteen standard dimensions were fixed, omitted, or drawn, with eligible pools and any filter or redraw history. Keep the original receipt if provenance matters. Routine play does not require inspecting every receipt.

Receipt consistency, file integrity and independent execution are separate. A matching SHA-256 verifies the file against the digest you trust from the original execution or archive. A new digest computed from a suspect copy cannot establish its origin. To verify independent execution, look for an observable tool invocation and output that link the original file to the draws. An activity summary or a statement that Python ran does not provide that link. Some tests exposed native execution. The final RC3 native sample and the checkpoint amendment’s selective sample produced checkable receipts without enough visible evidence to verify execution.

If native execution is unavailable, ask to continue with ordinary Surprise Me when randomness is optional. If independent selection is essential, keep setup open and use an external draw workflow. Missing execution visibility alone is not grounds for another draw.

### External utility assistance

The optional Standard v2.0 Python utility in this package was mechanically verified for Standard draws and redraws. A player or authorized Work task can run it in a local Python environment. It uses the standard library. Python 3.9 is the intended minimum, with execution verified on 3.12.14 and 3.15.3. The utility draws from the supplied plan. The narrator or player decides which choices are compatible with the story and authorized.

1. Ask the narrator to prepare an external draw plan with your fixed choices, delegated dimensions and omissions. Ask it to wait. Review any narrowed or substituted pools before execution.
2. Give the plan to the approved runner or Work, using the [utility instructions](Randomization-Utility/README.md). Keep the story chat in setup while the external tool runs. Retain the executed plan, original receipt, and console output showing selections. Save the independently checked original SHA-256 separately from the receipt so it remains available as a trusted reference. Keep private story details in an authorized workspace.
3. Return the original receipt to your story project or chat. Tell the narrator which externally drawn foundations to use and whether to continue setup or begin. Ask it to preserve the receipt reference and verification status in Story State. Record unsupported or unobservable provenance accurately.

New utility receipts identify Engine 2.0 and use receipt schema 2.0. A redraw requires the original bytes and a trusted, independently checked SHA-256 of a compatible Standard 2.0 predecessor. The utility checks the receipt internally and checks the latest eligible pool for each dimension. It opens only the immediate predecessor. To audit the cumulative history, verify each original and compare it with the records carried into the next revision. [Receipt-chain audit instructions](Randomization-Utility/README.md#audit-a-receipt-chain-separately) The Standard utility rejects RC3 predecessors even when their digest matches. Retain historical RC3 receipts and their metadata byte for byte as story provenance. Migration preserves those selections. It does not authorize another draw or turn a historical receipt into a Standard redraw predecessor. Keep the permission to migrate a story separate from permission to redraw.

### When a redraw makes sense

Use the first valid selection. If an actual incompatibility requires a redraw, identify the conflicting requirement and authorize a redraw of only the affected delegated dimension. Keep fixed requirements and unaffected draws. Keep the older receipt, and use a new revision with the previous receipt’s hash and the redraw reason. Disliking a result is a reason to discuss changing the setup or withdrawing delegation, with that decision stated openly.

## Save and store checkpoints

A checkpoint consists of two complete snapshots of the same fictional moment.

| Record | Contents |
| --- | --- |
| **Story State** | Player-accessible configuration, established knowledge, possession and relationship details, chronology, current circumstances, and applicable narrative organization. |
| **Narrator State — CONTAINS SPOILERS** | Hidden canon, private NPC knowledge and intentions, offstage developments, conditional possibilities, and genuinely undecided matters. |

The narrator should automatically generate the initial pair when setup is finalized. It should deliver separate files named `Story State - 001.txt` and `Narrator State - 001 - CONTAINS SPOILERS.txt` when file generation is available. The handoff follows the first natural decision or action point of an authorized opening, or appears after finalized setup if you postponed play. You can keep playing before storage is confirmed.

Request later saves at points that are useful to you, such as session ends, major transitions, substantial time skips, chapter boundaries, configuration changes, or before a chat handoff. A request such as “Save here and give me both checkpoint files. Keep the current decision pending” makes the boundary clear. Later saves use the next checkpoint number. Saving should preserve the current story without moving time, settling open facts solely to fill the record, or resolving a decision for you.

### Store and verify a pair

1. **Download both files** from the handoff. Save copies somewhere you can find them, with names that preserve the checkpoint number and spoiler label.
2. **Upload both to Sources** in the current novel’s project. A file link or attachment in the conversation shows that a file was generated. Persistent project storage requires a separate upload or verified assisted action.
3. **Open both files from Sources and check their contents.** A file listed in Sources is present. Verification requires readable, complete and complementary files with matching internal title, story ID, engine version, checkpoint number, last covered event, time and place. For a spoiler-safe check, let an authorized helper open both privately. Have them confirm both were opened and report only the checkpoint number, pass or fail, and the type of issue if one occurred. If the helper cannot confirm access to both, leave the pair unverified.
4. **Keep the previous verified pair while checking the replacement.** Four guides plus one pair need six slots. Uploading a replacement before removing the old pair requires eight. Keep local backups for both.
5. **Remove superseded Sources only after the replacement passes.** Find the two older records by number and use the action menu on each entry to remove it from the story Project. Recheck that the four guides and both new records remain. If you lack two free slots, remove only earlier pairs that are already backed up and superseded. Keep the last verified pair and both local backups if you cannot make room. Removing an entry from Sources does not remove copies elsewhere.

Work can perform the same download, upload and reopening steps through an authorized browser session. Specify which project and checkpoint to handle, and ask for confirmation of the pair and its shared metadata. The tested workflow uses explicit assistance. The narrator does not maintain project sources in the background.

### Spoilers and missing file generation

A spoiler label is a warning. Whoever has access to the file can choose to open it. Keep a novel’s source permissions appropriate for your audience. Avoid asking for inline Narrator State unless you want its hidden information to appear in the chat. Ordinary prose and player-facing summaries should keep that material out.

If file generation is unavailable, the narrator should say so and avoid claiming a file was attached or stored. Ask it for inline Story State and manual copy/save/upload directions. It should ask your permission before exposing Narrator State directly. If you prefer to keep spoilers hidden, leave that checkpoint incomplete until a matching private half can be generated and stored. If you explicitly request an inline hidden export, keep it in a separate spoiler-labeled file and verify the pair before relying on it. The fallback test simulated unavailable tools and verified the player-safe inline handoff and withheld spoilers. Actual platform loss of file tools, later tool restoration, and inline hidden export were outside that test.


## Resume a story

In the current chat, keep playing or say “Continue from where we stopped.” If you need a new chat, keep it in the same novel project. Make the newest complete verified pair available in Sources. If you are restoring into a fresh project, install the correct runtime first, then add that novel’s records. “Resume the existing story from the newest complete matching checkpoint” is enough to signal recovery.

If play continued after the saved moment, supply the later established events or the relevant accessible transcript and any authorized corrections. Identify the exact current boundary. A saved pair supplies a baseline. Later established events can supersede it. If a newer pair is incomplete or disagrees internally, use the newest earlier complete pair. A lone record can supplement recovery only where you have independent support for its information. Keep unrelated or mismatched records separate.

On recovery, keep the established configuration, possessions, facts, knowledge boundaries, chapter conventions, and pending decisions. The original randomization receipt is useful when available. Recovery can use the selections and provenance already recorded in Story State if the original receipt is unavailable. Add no new draw merely because you changed chats. If the chapter position or another material fact is missing, answer the focused question. Leave genuinely undecided matters open. To keep a pending choice intact you can say, “Resume at the saved point and leave my answer pending.” Brief orientation is possible at the same moment. You can also resume and give the action you want resolved.

## Migrate a story

Migration changes the governing runtime for an ongoing novel. Resume under the previous runtime unless you want that change. Keep the original runtime files or archive reference and the complete pre-migration pair. Enter the destination runtime in a separate project for a trial when the change is consequential. Preserve the original project and its records until you have checked the new pair.

1. Make and verify a fresh complete checkpoint in the source runtime. Save the original receipt and provenance if the story was randomized.
2. Identify the source and destination runtimes. Record their component SHA-256 checksums or verified archive references. An initial-checkpoint-amended Standard runtime and the PER-011 Standard runtime can both identify themselves as Engine 2.0. The checksums distinguish the actual files.
3. Install and verify the destination runtime, then make the complete source pair available. Explicitly authorize migration. For example, “Migrate this story from the initial-checkpoint Standard v2.0 runtime to the frozen PER-011 Standard v2.0 runtime. Preserve the current decision and provide the next matching pair.”
4. Keep the story boundary fixed while migration is performed. Verify the new destination pair. It should retain the original identity, existing canon, configuration, chapter and volume organization, knowledge boundaries, pending decisions, and historical randomization provenance. The checkpoint number continues. Check that no scene was replayed or advanced. Download, store and verify the new pair, and retain the old pair. Resolve consequential compatibility questions before resuming.

A same-version migration from the checkpoint-amended Standard baseline to the staged PER-011 runtime succeeded from checkpoint 001 to 002. That story used Freeform without randomization. A separate historical Alpha.3-to-RC3 case preserved an older receipt along with canon and numbering. Keep any historical receipt as-is, including after an authorized move to Standard. The included Standard utility does not extend historical receipt chains. Other engine combinations and damaged or highly customized records may need separate review.

## Troubleshoot

- Cannot see the plus? Open the sidebar and hover over Projects in ordinary web Chat. If the installed app differs, use the illustrated web guide.
- Setup looks complete but nothing starts? Choose Chats in this Project and send “Guide me through a short mystery, one question at a time.” Say when to finalize and begin.
- Selected Default? Follow Find Projects on the web above. Keep all existing records and allow time for the change.
- Out of room? Back up all records. Keep the verified pair until the replacement can be stored and checked. File generation alone cannot complete this process.

| If you see this | What to do |
| --- | --- |
| The narrator seems unaware of a guide or uses the wrong runtime. | Check the selected story project, the entire Instructions field, and all four Sources. Reopen the files. Compare with the approved archive or request a Work readback. Remove or replace an obsolete copy only with authorization and a verified backup. |
| The person, tense, voice, or disclosure changes. | Restate the established preference out of story and ask to resume at the same point. Clarify whether the request corrects the last passage or applies to future narration. Save the corrected configuration when it matters. |
| A step was skipped, a detail changed, or the reply ran through the stopping point. | Name the last agreed moment, the omitted or altered detail, and where to end. For example, “Out of story, return to the unanswered question. Show me finishing the repairs as given, then stop when I shut the toolbox.” |
| The narrator acts or decides for your protagonist. | State that the invented action, thought, answer or promise is outside canon. Identify the last agreed boundary and provide the action or words you actually authorize. Check for later state records that may have inherited the error. |
| A chapter restarts, advances too early, or uses the wrong heading. | Identify the active division and intended numbering convention out of story. Correct the heading and active position at the same fictional boundary. Save a new pair after a consequential correction. |
| Two checkpoint files disagree, or just one is available. | Keep the last verified pair. Compare internal identifiers, time, location, version, and covered event. Ask which pair the narrator is using. If appropriate, regenerate both at the confirmed moment and verify the stored files. |
| File or randomization tools are unavailable. | Use the manual save or external draw procedures above. Preserve incomplete status if you cannot safely obtain both state files. Do not rely on claims of storage or execution that you cannot corroborate. |
| The narrator treats an accidental statement or character belief as canon. | Clarify out of story whether this is a correction, a character’s belief, an undiscovered fact, or a detail still open. Identify the authoritative version and ask for a corrected checkpoint if the existing record is consequentially wrong. |

Try a focused correction in the story before changing the engine. If a mistake repeats under the same conditions, retain a short, reproducible example. Permanent runtime changes belong in a separate development review.

## Know the limits

- **Literary quality varies.** Model choice and settings affect prose, dialogue, rhythm, and response endings. Even under validated settings, an occasional fragment, recap, generic exchange, skipped detail, or unnecessary handoff can appear.
- **Instructions can be missed.** A firm action boundary or pending decision can still be mishandled. Correct consequential errors while the relevant turn is easy to identify. Long campaigns and large contexts can lose details. Verified checkpoints, targeted recaps and separate story projects help recovery, with bounded evidence.
- **Checkpoint generation needs storage.** Persistent project files require manual or authorized Work-assisted handling and verification. An incomplete or expired attachment can require a retry or fallback.
- **Execution can be hard to verify.** Receipt structure, a matching hash, and execution provenance are separate. Native tools and the visibility of their activity vary.
- **Platform and account coverage is limited.** The validated browser and account configuration is described under installation. File limits, model options, workspace controls, and feature availability can differ. Voice interaction is exploratory. The tested operating path is written interaction.
- **Spoiler labels depend on user choice.** Anyone with access to Narrator State can deliberately read it. Treat it and transcripts containing hidden facts as private campaign material.
- **Advanced modules and the standalone app are outside this runtime.** Standard v2.0 runs in ChatGPT Projects. Portable module tooling, a dedicated story library, native save management, and integrated voice or local operation are planned or exploratory capabilities. Treat them as separate work.

### Campaign data and feedback

The Project INE [feedback privacy guidance](Player-Feedback-Guide.md) covers submissions to Project INE. Story conversations and files in ChatGPT follow OpenAI policies and your account or workspace settings. Project-only memory controls chat context. Sharing, retention and model improvement have separate controls. Review [ChatGPT Data Controls](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt).

## Give player feedback

The [Project INE feedback page](https://project-ine.github.io/feedback.html) lists the private form and public issue tracker. Read the [Player Feedback Guide](Player-Feedback-Guide.md) for privacy and preparation. Keep save files, receipts and transcripts private.

> I asked to stop when the key reached the desk. The narrator continued and answered for my character. This happened twice in Freeform.

An invented example like this is sufficient. Include successes and difficulties. No technical tests are required.
