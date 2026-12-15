"""Builds examples/sample-deck-python.pptx with every slide type of ubee_pptx.py."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "skills" / "ubee-design" / "scripts"))
from ubee_pptx import UbeeDeck

d = UbeeDeck()
d.title_slide("Wi-Fi 7 Home Gateway", "Product Line Management | Dec 2026")
d.agenda(["Market opportunity", "Product concept", "Roadmap", "Next steps"])
d.section("Market opportunity")
d.bullets("Why Wi-Fi 7 now", [
    "Operators are moving multi-gig plans to the mass market",
    ("Fiber and DOCSIS 4.0 push home speeds past 2 Gbps", 1),
    "Wi-Fi 6 gateways become the bottleneck inside the home",
    "Mesh and MLO cut truck rolls caused by coverage complaints",
])
d.two_column("Two build options", [
    "Faster time to market", "Reuses current platform", ("Lower NRE", 1)],
    ["Higher throughput", "Ready for 10G PON", ("Higher BOM", 1)],
    left_heading="Option A: tri-band refresh", right_heading="Option B: new platform")
d.table("Price and volume plan", [
    ["SKU", "Target price", "2027 volume", "Margin"],
    ["Gateway Base", "$119", "250,000", "18%"],
    ["Gateway Pro", "$159", "120,000", "22%"],
    ["Mesh Extender", "$69", "300,000", "25%"],
], note="Illustrative numbers for the sample deck only.")
d.kpis("Headline numbers", [("2.4x", "faster than Wi-Fi 6"), ("-30%", "coverage tickets"), ("Q3 2027", "first shipment")],
       note="Use 2 to 4 tiles. Put the number first and the label under it.")
d.closing("Thank you", "Questions and discussion")
out = HERE / "sample-deck-python.pptx"
d.save(out)
print("wrote", out)
