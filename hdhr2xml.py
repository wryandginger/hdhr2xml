#!/usr/bin/env python3
"""
Script to fetch DeviceAuth from discover.json on local network,
then use it to download a guide XML file from HDHomerun's API.
"""

import requests
import sys
from typing import Optional

def get_device_auth(url: str) -> Optional[str]:
    """Attempt to retrieve discover.json and extract DeviceAuth."""
    try:
        resp = requests.get(url, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        device_auth = data.get("DeviceAuth")
        if device_auth is not None:
            return device_auth
        else:
            print(f"Discovered JSON at {url} but 'DeviceAuth' missing. Try another URL.")
            return None
    except requests.RequestException as e:
        print(f"Failed to fetch {url}: {e}")
        return None

def download_guide(url: str, device_auth: str) -> None:
    """Download the guide XML file using the provided DeviceAuth."""
    try:
        # The URL is built with the DeviceAuth parameter.
        resp = requests.get(
            f"https://api.hdhomerun.com/api/xmltv?DeviceAuth={device_auth}",
            timeout=15,
            stream=True,
        )
        resp.raise_for_status()
        # Write the content directly to file, respecting compression if any.
        with open("guide.xml", "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                f.write(chunk)
    except requests.RequestException as e:
        print(f"Failed to download guide XML: {e}")

def main():
    # Try the two possible URLs for discover.json.
    candidate_urls = [
        "http://hdhomerun.local/discover.json",
        "http://192.XXX.XXX.XXX/discover.json"
    ]

    device_auth = None
    for url in candidate_urls:
        print(f"Attempting to fetch discover.json from {url}...")
        auth = get_device_auth(url)
        if auth:
            device_auth = auth
            break

    if not device_auth:
        print("Could not obtain a valid DeviceAuth from the discovered JSON.")
        return

    print(f"Retrieving guide XML with DeviceAuth: {device_auth}")
    download_guide(
        url="https://api.hdhomerun.com/api/xmltv?DeviceAuth={device_auth}",
        device_auth=device_auth
    )

if __name__ == "__main__":
    main()
