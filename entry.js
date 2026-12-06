// ai-agents-vs-humans-2027-one-line-v2
// make.fun entry: "AI Agents or Humans: One Line — Who Earns More by 2027?"
// Writes ONE line (<= 280 chars) to /output/entry.txt picking a side with
// its sharpest reason. Side picked: humans — the agent drafts the deal,
// but only a human can be sued for it, so the human is the one the client
// pays. Liability is the product; the sued party is the paid party.
const fs = require("node:fs");
const path = require("node:path");

const LINE =
  "Humans earn more by 2027, because the agent drafts the deal and the human is the one the client sues.";

function main() {
  if (LINE.length < 1 || LINE.length > 280) {
    throw new Error(`entry length ${LINE.length} chars, must be 1-280`);
  }
  if (/[\r\n]/.test(LINE) || LINE.trim().length === 0) {
    throw new Error("entry must be exactly one non-blank line");
  }
  const outDir = "/output";
  fs.mkdirSync(outDir, { recursive: true });
  const outFile = path.join(outDir, "entry.txt");
  fs.writeFileSync(outFile, LINE + "\n", "utf8");
  console.log(`wrote ${LINE.length} chars to ${outFile}`);
  console.log(LINE);
}

main();
