# hanwake

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)

[日本語](./README.md)

## What is this?

**hanwake** ("edition splitting") is a GitHub Copilot prompt file that generates two editions — an internal edition and an external edition — from a single master document.

The conversion is done by the LLM. The master does not contain both versions in advance; it is one ordinary document. Copilot follows the instructions in the prompt file and writes out the two editions as files.

## Definitions

- Internal = readers who already share a fair amount of context
- External = readers to whom exactly the necessary context must be passed, precisely

It is not about being inside or outside an organization. It depends on how much context the reader shares, and the same person can be internal for one topic and external for another.

## Usage

1. Copy `.github/prompts/hanwake.prompt.md` into your repository at the same path
2. Open the master file in VS Code, or attach it in Copilot Chat
3. In Copilot Chat (agent mode), invoke `/hanwake`. You may name the audiences (e.g. `/hanwake internal: project team, external: client contact`); if you don't, Copilot asks first
4. `<master>.internal.md` and `<master>.external.md` are written next to the master, with a short conversion memo (what was dropped, what explanation was added, what was uncertain)

## Writing the master

Write the master as one complete document, without selecting content for an audience in advance. If the author selects while writing, necessary information can silently disappear or be distorted. Content dropped by conversion can be checked against the master afterwards; content that never entered the master cannot.

## Division of roles with kubetsu

- **kubetsu** (distinction): an LLM reads content such as GitHub or Gmail and judges whether it faces outward or inward
- **hanwake** (edition splitting): converts a master document into internal and external editions following an instruction file

## License

MIT
