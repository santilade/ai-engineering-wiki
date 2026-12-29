# Transcript Vocabulary

Terms that speech-to-text (YouTube captions, Whisper) gets wrong in this wiki's domain. Claude checks every transcript against this list during ingest and adds new entries after each transcript ingest (see "Transcripts" in CLAUDE.md). `video2raw` sends the Term column to Whisper as a spelling hint.

Add a term once it was misheard or is likely to be: product and company names, people, acronyms, jargon. Common words go here only as a phrase that gets misheard ("merge to main").

| Term | Heard as | Notes |
|---|---|---|
| LLMs | yellow lamps | Whisper small |
| merge to main | merge domain | |
| Tessl | Tessel | AI-native development company; Patrick Debois works there |
