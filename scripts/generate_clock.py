from datetime import datetime, timezone
from pathlib import Path
from html import escape

# Get current UTC time
now = datetime.now(timezone.utc)

clock = now.strftime("%H:%M:%S")
date = now.strftime("%A, %d %B %Y").upper()
updated = now.strftime("%H:%M UTC")

# SVG dashboard
svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
width="900" height="270" viewBox="0 0 900 270">

<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#080D0B"/>
    <stop offset="100%" stop-color="#101A14"/>
  </linearGradient>
  <filter id="glow">
    <feGaussianBlur stdDeviation="3" result="blur"/>
    <feMerge>
      <feMergeNode in="blur"/>
      <feMergeNode in="SourceGraphic"/>
    </feMerge>
  </filter>
</defs>

<rect width="900" height="270" rx="18" fill="url(#bg)"/>
<rect x="1" y="1" width="898" height="268" rx="18"
fill="none" stroke="#39FF88" stroke-opacity=".45"/>

<text x="35" y="42" fill="#39FF88"
font-family="monospace" font-size="17" letter-spacing="3">
DEV MADNESS // UTC CLOCK
</text>

<circle cx="850" cy="35" r="6" fill="#39FF88"
filter="url(#glow)"/>
<text x="830" y="60" fill="#39FF88"
font-family="monospace" font-size="10" text-anchor="end">
ONLINE
</text>

<text x="450" y="155" text-anchor="middle"
fill="#39FF88" font-family="monospace"
font-size="94" font-weight="bold"
filter="url(#glow)">{clock}</text>

<text x="450" y="195" text-anchor="middle"
fill="#C1D8C9" font-family="monospace"
font-size="19" letter-spacing="2">
{escape(date)}
</text>

<path d="M35 220 H865" stroke="#244332"/>
<text x="35" y="246" fill="#668C75"
font-family="monospace" font-size="13">
TIMEZONE: UTC +00:00
</text>
<text x="865" y="246" text-anchor="end"
fill="#668C75" font-family="monospace" font-size="13">
UPDATED: {updated}
</text>

</svg>
"""

output = Path("assets/clock.svg")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(svg, encoding="utf-8")

print(f"Clock generated: {clock} UTC")
