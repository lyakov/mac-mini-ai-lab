# Decisions · 21 December 2026

| Decision | Reason |
|---|---|
| Separate public MIT repository, numbered source chapters and generated manuals | Keep the Mac build reproducible without changing TrashCan AI |
| Native macOS, on demand, local console plus Windows SSH | Support interactive setup and remote experiments without a persistent server |
| Local administrator and separate standard user, no Apple Account | Separate maintenance from daily work and keep research out of cloud sync |
| FileVault and planned APFS encryption for AI-LAB | Protect both storage devices. Retain recovery information separately |
| Delay backup hardware | Use replaceable inputs until a separate Time Machine disk passes both restore tests |
| Start with llama.cpp, then MLX-LM | Establish cross-machine comparisons before testing a second runtime |
| Fast, general, code, quality, vision and embedding roles | Choose models by measured workload. One model can fill multiple roles |
| Terminal, API and native Open WebUI, dashboard after baseline | Measure monitoring overhead separately |
| Architecture, implementation and independent review | Require reproducible checks and owner approval for publication |
