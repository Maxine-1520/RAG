#!/usr/bin/env python3
"""
Download Swagger UI and ReDoc static assets for offline use
Run this script once in an online environment to download necessary assets
"""
import os
import urllib.request
import json
from pathlib import Path

# Swagger UI version and assets
SWAGGER_UI_VERSION = "5.9.0"
SWAGGER_UI_ASSETS = {
    "swagger-ui-bundle.js": f"https://cdn.jsdelivr.net/npm/swagger-ui-dist@{SWAGGER_UI_VERSION}/swagger-ui-bundle.js",
    "swagger-ui-standalone-preset.js": f"https://cdn.jsdelivr.net/npm/swagger-ui-dist@{SWAGGER_UI_VERSION}/swagger-ui-standalone-preset.js",
    "swagger-ui.css": f"https://cdn.jsdelivr.net/npm/swagger-ui-dist@{SWAGGER_UI_VERSION}/swagger-ui.css",
}

# ReDoc version and assets
REDOC_VERSION = "2.1.3"
REDOC_ASSETS = {
    "redoc.standalone.js": f"https://cdn.jsdelivr.net/npm/redoc@{REDOC_VERSION}/bundles/redoc.standalone.js",
}

# Output directory
STATIC_DIR = Path(__file__).parent / "static" / "swagger-ui"
STATIC_DIR.mkdir(parents=True, exist_ok=True)


def download_file(url: str, filepath: Path):
    """Download a file from URL to filepath"""
    print(f"Downloading {filepath.name}...")
    try:
        urllib.request.urlretrieve(url, filepath)
        print(f"✓ Downloaded {filepath.name}")
        return True
    except Exception as e:
        print(f"✗ Failed to download {filepath.name}: {e}")
        return False


def main():
    """Download all Swagger UI and ReDoc assets"""
    print("=" * 60)
    print("Downloading Swagger UI and ReDoc assets for offline use")
    print("=" * 60)
    print()
    
    success_count = 0
    total_count = len(SWAGGER_UI_ASSETS) + len(REDOC_ASSETS)
    
    # Download Swagger UI assets
    print("Downloading Swagger UI assets...")
    for filename, url in SWAGGER_UI_ASSETS.items():
        filepath = STATIC_DIR / filename
        if download_file(url, filepath):
            success_count += 1
        print()
    
    # Download ReDoc assets
    print("Downloading ReDoc assets...")
    for filename, url in REDOC_ASSETS.items():
        filepath = STATIC_DIR / filename
        if download_file(url, filepath):
            success_count += 1
        print()
    
    # Save version info
    version_info = {
        "swagger_ui_version": SWAGGER_UI_VERSION,
        "redoc_version": REDOC_VERSION,
        "assets": {
            **{f"swagger-ui/{k}": k for k in SWAGGER_UI_ASSETS.keys()},
            **{f"swagger-ui/{k}": k for k in REDOC_ASSETS.keys()},
        }
    }
    version_file = STATIC_DIR / "version.json"
    with open(version_file, "w") as f:
        json.dump(version_info, f, indent=2)
    print(f"✓ Saved version info to {version_file}")
    
    print()
    print("=" * 60)
    if success_count == total_count:
        print(f"✓ Successfully downloaded all {total_count} assets")
        print(f"Assets saved to: {STATIC_DIR}")
        print()
        print("You can now use the API in offline mode!")
    else:
        print(f"⚠️  Downloaded {success_count}/{total_count} assets")
        print("Some assets failed to download. Please check your internet connection.")
    print("=" * 60)


if __name__ == "__main__":
    main()

