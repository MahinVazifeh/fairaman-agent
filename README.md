# FAIRaman Agent

An LLM agent that turns messy Raman spectroscopy metadata into the
[FAIRaman](https://github.com/Maugeri-Nanomed-Lab/FAIRaman) format.

> **Status: work in progress.** The setup and the first value rules are ready.
> The agent itself is not built yet.

## The problem

Raman metadata is often written by hand, and every lab uses different names.
For example, `Pat. no: D001` and `Patient ID: D001` mean the same thing.
Fixing this by hand is slow and can cause mistakes.

## How it will work

1. A local LLM reads the messy text and suggests a value for each FAIRaman field.
2. FAIRaman checks that the core fields are not empty.
3. Python rules check that the values make sense.
4. Errors go back to the LLM, which tries to correct them.
5. The loop stops when the metadata is valid or a round limit is reached.

The LLM only suggests values. Python code decides if they are valid.
If a value is not in the source text, the agent must report it as missing
and not invent it.

## Example

Input:

```text
Pat. no: D001, Laser: 785nm, acquired 5 sec, 3 scans
```

Goal:

| FAIRaman field | Value |
|---|---|
| `SAMPLE.SAMPLE_DONOR.donor_id` | `D001` |
| `ENTRY.instrument.laser.wavelength` | `785` |
| `ENTRY.measurement.exposure_time` | `5` |
| `ENTRY.measurement.accumulation_count` | `3` |

## Setup

You need Python 3.11. These commands are for Windows PowerShell:

```powershell
git clone https://github.com/MahinVazifeh/fairaman-agent.git
cd fairaman-agent
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run the current checks:

```powershell
.\venv\Scripts\python.exe check_setup.py
.\venv\Scripts\python.exe rules.py
```

The agent will also need [Ollama](https://ollama.com) and a local model:

```powershell
ollama pull qwen3.5:4b
```

## Roadmap

- [x] Project setup
- [ ] Value rules: numbers (done), allowed words, dates
- [ ] Synthetic test files with correct answers
- [ ] Baseline without an LLM
- [ ] Single LLM call
- [ ] Agent with a correction loop
- [ ] Evaluation of all three methods
- [ ] API, Docker and tests

## Data

This project uses only synthetic or public data. It contains no patient data.