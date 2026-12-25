// Phone at 1%: The Funniest Excuse — one line, at most 140 characters.
// Writes the phone's last excuse to /output/entry.txt.
import { mkdirSync, writeFileSync } from "node:fs";
const line = "I spent my last 1% proving I was right in the group chat. Tell the charger I regret nothing—except opening the flashlight.";
if (line.length > 140) throw new Error("line too long: " + line.length);
mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", line + "\n");
console.log(line);
