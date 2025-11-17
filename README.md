# Web3 Metadata Generator

This repository contains a minimal command-line tool that prints metadata for several Web3 privacy and cryptography technologies. The script uses only the Python standard library and works fully offline. It generates a SHA-256–based identifier derived from the tool's description to provide a reproducible fingerprint for each item.

The repository must contain only two files:
- `app.py`
- `README.md`


## Purpose

The goal of this project is to provide a simple local reference for Web3 technologies related to:
- zero-knowledge privacy (Aztec),
- fully homomorphic encryption (Zama),
- cryptographic soundness and verification.

Each tool entry can be queried from the command line and includes:
- a name,
- a domain classification,
- a summary,
- an automatically generated metadata hash.


## Installation

Requirements:
- Python 3.10 or newer.

Steps:
1. Create a GitHub repository with any name.
2. Add `app.py` and this README to the root folder.
3. Make sure Python is available on your system.
4. No external dependencies are required.


## Usage

List all included Web3 tools:
python app.py --list

Show metadata for a specific tool:
python app.py --tool aztec

Valid keys:
aztec  
zama  
soundness  


## Included Tool Descriptions

Aztec Network  
A privacy-first rollup that enables private, encrypted smart contract execution using zero-knowledge cryptography.

Zama FHE  
A technology stack for performing computations directly on encrypted data using fully homomorphic encryption.

Soundness Verification  
A conceptual category referencing systems and methods that ensure protocols remain cryptographically correct.


## Output Format

The script prints:
- A deterministic SHA-256 identifier.
- The tool name.
- The domain classification.
- A short summary.

This makes it useful for documentation, indexing, prototyping, or educational demonstrations.


## Notes

This is a simplified overview of real-world cryptographic technologies.  
For production-grade usage or research, always refer to official documentation and specifications.
