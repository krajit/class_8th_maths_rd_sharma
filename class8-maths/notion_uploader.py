import os
import re
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

NOTION_API_KEY = os.getenv("NOTION_TOKEN")
NOTION_DATA_SOURCE_ID = os.getenv("NOTION_DATA_SOURCE_ID")

# Resolve relative to this script so it works from any working directory
SCRIPT_DIR = Path(__file__).resolve().parent
file_path = SCRIPT_DIR / "chapters" / "ch14-area.md"

def upload_card(card_id, card_body,
                 card_type, topic, difficulty):
    properties = {
        "Card ID": {"title": [{"text": {"content": card_id}}]},
        "Topic": {"rich_text": [{"type": "text", "text": {"content": topic}}]},
        "Difficulty": {"number": difficulty},  # None is sent as an empty value
    }
    # Notion rejects a select option with an empty name, so only send Type if present
    if card_type:
        properties["Type"] = {"rich_text": [{"type": "text", "text": {"content": card_type}}]}

    response = requests.post(
        "https://api.notion.com/v1/pages",
        headers={
            "Authorization": f"Bearer {NOTION_API_KEY}",
            "Content-Type": "application/json",
            "Notion-Version": "2026-12-01",
        },
        json={
            "parent": {"data_source_id": NOTION_DATA_SOURCE_ID},
            "properties": properties,
            "markdown_version": "v2",
            "markdown": card_body,
        },
    )
    if not response.ok:
        print(card_id, response.status_code, response.text)


text = file_path.read_text(encoding="utf-8")

# Match <card ...attributes...> body </card>; attributes are optional
cards = re.findall(r"<card\b([^>]*)>(.*?)</card>", text, flags=re.DOTALL)

for i, (attr_text, card) in enumerate(cards):
    card = card.strip()

    # Parse key="value" pairs from the opening tag
    attrs = dict(re.findall(r'(\w+)\s*=\s*"([^"]*)"', attr_text))
    card_id = attrs.get("id", f"card-{i + 1}")
    card_type = attrs.get("type", "")
    topic = attrs.get("topic", "")
    difficulty = int(attrs["difficulty"]) if attrs.get("difficulty", "").isdigit() else None

    heading_match = re.search(r"(?m)^#{1,2}\s+(.+)$", card)
    title = heading_match.group(1).strip() if heading_match else (topic or f"Card {i + 1}")

    print(f"{card_id} | {card_type} | {topic} | difficulty={difficulty} | {title}")
    upload_card(card_id, card, card_type, topic, difficulty)

