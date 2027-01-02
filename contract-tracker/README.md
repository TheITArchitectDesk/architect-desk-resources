# Contract Tracker agent for Microsoft 365 Copilot

From [The Architect Desk](https://www.youtube.com/@TheITArchitectDesk).

Ask your contracts. The agent reads them and tells you in the chat what matters most: **the last day you can cancel**, with a traffic light for each contract. No spreadsheet to maintain.

## What's inside

| File | What it is for |
|---|---|
| `contract-tracker.zip` | The finished skill. Upload this file to your agent |
| `prompts/` | Agent description, instructions and three suggested prompts |
| `sample-contracts/` | Eight fictional contracts to test it |
| `sample-contracts-expected-results.md` | What the agent should find |
| `skill/` | The same skill unzipped, if you want to change it |

## Set it up

1. Upload the sample contracts to a folder in SharePoint or OneDrive.
2. In Copilot, create a new agent and paste `01-agent-description.txt`.
3. Open the **Configure** tab and replace the instructions with `02-agent-instructions.txt`.
4. Under **Knowledge**, add the contract files **one by one, not the folder**. With up to 20 selected files, Copilot searches their full content. With a folder, it only uses what looks relevant, so a contract could be missed.
5. Check that **Create documents, charts, and code** is on. It usually is. Depending on your version, you find it under **Capabilities** or behind the gear icon in the **Knowledge** section. The skill needs it to calculate the deadlines.
6. Under **Skills**, select **Add** and upload `contract-tracker.zip`.
7. Under **Suggested prompts**, delete the ones Agent Builder made and add the three from `03-suggested-prompts.txt`. Then create the agent.
8. Run it and compare the result with `sample-contracts-expected-results.md`.

## Use it with your own contracts

- Check first that you may use these contracts with Copilot.
- Change the number of files in the first suggested prompt. The agent compares it with what it has read and warns you if they differ.
- For a new contract, add the file to the agent and run the prompt again.
- More than 20 files? Build one agent per topic, for example IT, buildings and insurance.
- Scanned contracts without selectable text can fail. Check those by hand.

## Use it once a month

Agent Builder agents run when you click, not on a schedule. Put one monthly entry in your calendar, for example "Ask the Contract Tracker", and click **What must I decide?**

## Change it

- Warning after 180 instead of 90 days: the numbers at the top of `skill/scripts/deadlines.py`
- Another field to check, for example a data protection agreement: `skill/SKILL.md`

Then zip `SKILL.md` and the `scripts` folder. `SKILL.md` must be at the top level of the ZIP.

## Good to know

- **Always check a date in the contract before you act on it.** AI can misread a clause.
- "Last day to cancel" is the day your notice must arrive. Send it earlier.
- This is not legal advice. All sample companies and contracts are fictional.
- Not affiliated with Microsoft. Provided as is, without support or warranty.
