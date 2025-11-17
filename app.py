#!/usr/bin/env python3
import argparse
import hashlib
import time

WEB3_TOOLS = {
    "aztec": {
        "name": "Aztec Network",
        "domain": "zk privacy L2",
        "description": "A programmable zero-knowledge rollup enabling private transactions and encrypted smart contracts."
    },
    "zama": {
        "name": "Zama FHE",
        "domain": "Fully Homomorphic Encryption",
        "description": "Tooling that allows blockchains and applications to compute directly on encrypted data using FHE."
    },
    "soundness": {
        "name": "Soundness Verification",
        "domain": "Cryptographic correctness",
        "description": "A category representing tools that ensure protocols behave correctly under formal soundness guarantees."
    }
}

def generate_hash(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()

def list_tools():
    for key, data in WEB3_TOOLS.items():
        print(f"- {key}: {data['name']} ({data['domain']})")

def show_tool(key: str):
    data = WEB3_TOOLS[key]
    text = f"{data['name']}|{data['domain']}|{data['description']}|{time.time()}"
    print("Identifier:", generate_hash(text))
    print("Name:", data['name'])
    print("Domain:", data['domain'])
    print("Summary:", data['description'])

def main():
    parser = argparse.ArgumentParser(description="Web3 Privacy + Cryptography Metadata Generator")
    parser.add_argument("--list", action="store_true", help="List available Web3 tools.")
    parser.add_argument("--tool", type=str, help="Show metadata for a tool (aztec, zama, soundness).")
    args = parser.parse_args()

    if args.list:
        list_tools()
        return

    if args.tool:
        key = args.tool.lower()
        if key not in WEB3_TOOLS:
            print("Unknown tool. Available options:")
            list_tools()
            return
        show_tool(key)
        return

    print("Examples:")
    print("  python app.py --list")
    print("  python app.py --tool aztec")

if __name__ == "__main__":
    main()
