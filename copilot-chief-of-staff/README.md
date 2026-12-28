# Chief of Staff agent for Microsoft 365 Copilot

The prompts, skill and PowerPoint template from my video **"I Built My Own Chief of Staff Agent in Copilot"** on [The Architect Desk](https://www.youtube.com/@TheITArchitectDesk).

One click gives you a morning briefing. One click builds your weekly status report as a PowerPoint deck. No code and no Copilot Studio.

## What's inside

| File | What it is for |
|---|---|
| `weekly-status-report.zip` | The finished skill. Upload this file to your agent |
| `prompts/01-agent-description.txt` | Describe the agent to Agent Builder |
| `prompts/02-agent-instructions.txt` | The agent's instructions |
| `prompts/03-morning-briefing.txt` | Suggested prompt: morning briefing |
| `prompts/04-weekly-status-report.txt` | Suggested prompt: weekly status report |
| `skill/` | The same skill unzipped, if you want to change it |

## What you need

- A Microsoft 365 Copilot licence, because the agent uses Outlook and Teams as knowledge
- Agent Builder, which is part of Copilot

## Set it up

1. In Copilot, create a new agent and paste `01-agent-description.txt`.
2. Open the **Configure** tab and replace the instructions with `02-agent-instructions.txt`.
3. Under **Knowledge**, add your emails and the Teams channels you want it to read.
4. Under **Capabilities**, turn on the option to generate documents, charts and code.
5. Under **Skills**, select **Add** and upload `weekly-status-report.zip`.
6. Add prompts 03 and 04 as **suggested prompts**, then create the agent.

Menu names can differ slightly in your tenant.

## Use your own PowerPoint design

1. Open `skill/assets/status-template.pptx` and go to **View > Slide Master**.
2. Change colours, fonts and logo. **Keep the layout names and placeholder names**, because the skill looks for them.
3. The table colours are set in `skill/SKILL.md`, in the `table()` function. Change them there.
4. Open the `skill` folder, select `SKILL.md` and `assets`, and zip those two. `SKILL.md` must be at the top level of the ZIP, not inside another folder.

## Good to know

- The report is a draft. Read it before you send it.
- Check your company's rules before you let an agent read your mail.
- All names and content in the template are fictional.
- Not affiliated with Microsoft. Provided as is, without support or warranty.

Did it work for you? Tell me in the comments under the video.
