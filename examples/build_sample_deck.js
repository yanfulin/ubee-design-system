// Builds examples/sample-deck-js.pptx with every helper of ubee-pptxgenjs.js.
// Run from a folder where `npm install pptxgenjs` was done, or set NODE_PATH.
const path = require("path");
const { createUbeeDeck } = require(path.join(__dirname, "..", "skills", "ubee-design", "scripts", "ubee-pptxgenjs.js"));

const d = createUbeeDeck({ title: "Wi-Fi 7 Home Gateway" });
d.titleSlide("Wi-Fi 7 Home Gateway", "Product Line Management | Dec 2026");
d.agenda(["Market opportunity", "Product concept", "Roadmap", "Next steps"]);
d.section("Market opportunity");
d.bullets("Why Wi-Fi 7 now", [
  "Operators are moving multi-gig plans to the mass market",
  { text: "Fiber and DOCSIS 4.0 push home speeds past 2 Gbps", level: 1 },
  "Wi-Fi 6 gateways become the bottleneck inside the home",
  "Mesh and MLO cut truck rolls caused by coverage complaints",
]);
d.twoColumn("Two build options",
  ["Faster time to market", "Reuses current platform", { text: "Lower NRE", level: 1 }],
  ["Higher throughput", "Ready for 10G PON", { text: "Higher BOM", level: 1 }],
  { leftHeading: "Option A: tri-band refresh", rightHeading: "Option B: new platform" });
d.table("Price and volume plan", [
  ["SKU", "Target price", "2027 volume", "Margin"],
  ["Gateway Base", "$119", "250,000", "18%"],
  ["Gateway Pro", "$159", "120,000", "22%"],
  ["Mesh Extender", "$69", "300,000", "25%"],
], { note: "Illustrative numbers for the sample deck only." });
d.kpis("Headline numbers", [["2.4x", "faster than Wi-Fi 6"], ["-30%", "coverage tickets"], ["Q3 2027", "first shipment"]],
  { note: "Use 2 to 4 tiles. Put the number first and the label under it." });
d.closing("Thank you", "Questions and discussion");
d.save(path.join(__dirname, "sample-deck-js.pptx")).then((f) => console.log("wrote", f));
