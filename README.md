# OT/ICS Defensive Tools

A collection of Python utilities for passive industrial cybersecurity analysis, evidence integrity, and incident reporting.

## Tool 01 — PCAP Evidence Hasher

Calculates the SHA-256 fingerprint of a capture file and displays its filename and size without modifying the original evidence.

### Usage

```python
python pcap_evidence.py capture.pcap
