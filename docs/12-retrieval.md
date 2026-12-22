## 12. Retrieval and automation experiments

Start with a small synthetic collection and 12 questions, including four with no answer. Test direct prompting first. Then split by section, initially about 500 tokens with 60 overlapping. Preserve source IDs and line ranges. Record embedding model version, chunk size and index version. Retrieve five passages per question and require citations or an explicit insufficient-evidence response.

Measure whether the correct passage appears in the top five, whether citations support the answer and whether all unanswerable questions are handled correctly. Change only one setting per trial. Replace one document, rebuild affected entries and verify the old answer disappears. Rebuild the index when changing embedding models.

For automation, begin with read-only input and a separate draft output folder. Use source hashes to skip duplicates. Test a corrupt document and a repeated run. Log failures without copying sensitive content. Require human review before sending, publishing, deleting or modifying originals. Keep cloud fallback disabled for offline tests.
