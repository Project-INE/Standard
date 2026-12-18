# Start here · Public Test 1

[Setup](Quick-Start.md) · [Feedback privacy](Player-Feedback-Guide.md) · [Responsible Use and Narrative Publication](Responsible-Use-and-Narrative-Publication.md)

Project INE Standard uses a large language model (LLM), a form of artificial intelligence, inside a ChatGPT Project. You control the protagonist’s choices and dialogue. The narrator portrays the world and resolves what happens when you try something.

1. Read the [Quick Start](Quick-Start.md) and create a new **Project-only** project for one story.
2. Paste the Instructions and upload the four guides. Open Chats in the same Project and send your first request. The operating guide and optional Python tool stay outside the story’s Sources.
3. Begin a story or restore its existing checkpoint pair. Download and store both records when you save.

The [Release and Operating Guide](INE-Standard-v2.0-Release-and-Operating-Guide.md) covers detailed setup, play, recovery, and troubleshooting. Use the [Player Feedback Guide](Player-Feedback-Guide.md) if you want to record your experience. The [optional randomization utility](Randomization-Utility/README.md) is for players who want independently verifiable external draws.

Public Test 1 is a prerelease for community evaluation. Engine version and receipt schema are both 2.0. Existing stories on the same Standard 2.0 runtime need no migration. See the [Release Notes](Release-Notes.md) for scope and limitations.

### Compatibility and usage

The package is free. Play uses your own ChatGPT account and its plan, model availability, usage allowances and upload limits. Available tools and reasoning levels can differ in Project-only memory. Check the picker inside the story Project before you start. ChatGPT may limit access during a session. Keep local backups so you can resume later.

The documented workflow was tested on the web in Windows using a personal ChatGPT Plus account. Native apps and the complete Free workflow were outside testing. Four guides plus the first stored checkpoint pair use six Project file slots. Allow eight while you verify a replacement. Upload, verify and manage the files yourself.

[Online documentation](https://project-ine.github.io/) · [Feedback](https://project-ine.github.io/feedback.html)

### Licensing

The runtime and documentation use CC BY 4.0. The optional utility, tests and example input use MIT. INE adds no attribution, royalty, publication or licensing requirements to stories you create with it. [Package licenses](LICENSE.md)

### Check the files

The [SHA-256 manifest](SHA256SUMS.txt) lists every package file except the manifest itself. Unzip the entire folder so its links and test paths stay intact. If you have `sha256sum`, open a terminal in the extracted package folder and run `sha256sum -c SHA256SUMS.txt`. In PowerShell, `Get-FileHash -Algorithm SHA256 -LiteralPath 'Runtime/Project-Instructions-2.0.txt'` shows the hash for that file. Compare it with the same line in the manifest. Apply the same check to every file when verifying the package.


When sharing substantial AI-generated prose publicly, please disclose the role of AI, credit Project INE where practicable and describe your contributions accurately. This request is voluntary. Private play requires no disclosure. See [Responsible Use and Narrative Publication](Responsible-Use-and-Narrative-Publication.md).
