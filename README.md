# Ocean Liner 3D Simulator

An interactive 3D simulator of four famous ocean liners, built with Three.js and served with Streamlit.

The original version of this project is still live, for comparison:
https://woellertitanic-3d-simulation-fgfujwzfxd6na4wawswdlg.streamlit.app/

## Ships (true relative scale, 1 unit ≈ 10 ft)
- **RMS Titanic** (1912): White Star livery, gold sheer line, buff funnels with black tops
- **RMS Lusitania** (1907): Cunard red funnels with black tops and bands, four propellers
- **HMHS Britannic** (1916): hospital-ship white with green band and red crosses, gantry davits, 54 lifeboats (shown 5% enlarged)
- **SS United States** (1952): 990 ft, finned red/white/blue teardrop funnels, aluminum superstructure

## Features
- Sinking scenarios: Iceberg, Sea Mine, Torpedo, Island Crash, Rogue Wave (capsize)
- Hull breakup, debris, lifeboats that lower and row away
- Dodge challenge: Icebergs, Torpedoes, Mines or Everything, with best scores
- Skies: Daylight, Red Sunset, Sea-Green Evening, Starlight Night (moon and northern lights)
- Speed slider (each ship's real top speed), synthesized horn, engine, ocean and SOS Morse with distress rockets

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
