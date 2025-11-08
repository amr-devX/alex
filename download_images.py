#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script to download images for Alexandria tourism website
This script downloads high-quality images from Unsplash based on place names
"""

import os
import requests
from urllib.parse import quote

# Create directories if they don't exist
directories = ['images/historical', 'images/religious', 'images/cultural', 'images/food', 'images/entertainment']
for directory in directories:
    os.makedirs(directory, exist_ok=True)

# Places with their search queries and filenames
places = {
    'historical': [
        {'query': 'Qaitbay Citadel Alexandria Egypt', 'filename': 'qaitebay.jpg'},
        {'query': 'Pompey Pillar Alexandria Egypt', 'filename': 'pompey-pillar.jpg'},
        {'query': 'Roman Theater Alexandria Egypt', 'filename': 'roman-theater.jpg'},
        {'query': 'Montazah Palace Alexandria Egypt', 'filename': 'montazah-palace.jpg'},
        {'query': 'Royal Jewelry Museum Alexandria', 'filename': 'jewelry-museum.jpg'},
        {'query': 'Catacombs Kom El Shoqafa Alexandria', 'filename': 'kom-el-shokafa.jpg'},
        {'query': 'Bahari Alexandria Egypt', 'filename': 'bahari-alexandria.jpg'},
    ],
    'religious': [
        {'query': 'Abu Al Abbas Al Mursi Mosque Alexandria', 'filename': 'abo-elabbas-mosque.jpg'},
        {'query': 'Saint Mark Coptic Church Alexandria', 'filename': 'st-mark-church.jpg'},
    ],
    'cultural': [
        {'query': 'Bibliotheca Alexandrina Library', 'filename': 'alexandria-library.jpg'},
        {'query': 'Fine Arts Museum Alexandria Egypt', 'filename': 'fine-arts-museum.jpg'},
        {'query': 'Art Center Alexandria Egypt', 'filename': 'art-center.jpg'},
        {'query': 'Nabi Daniel Street Alexandria', 'filename': 'nabi-danial-street.jpg'},
    ],
    'food': [
        {'query': 'Mohamed Ahmed Restaurant Alexandria', 'filename': 'mohamed-ahmed-restaurant.jpg'},
        {'query': 'Shaban Fish Restaurant Alexandria', 'filename': 'shaban-fish.jpg'},
        {'query': 'Feteer El Aalat Alexandria', 'filename': 'feteer-elaalat.jpg'},
    ],
    'entertainment': [
        {'query': 'Antoniades Gardens Alexandria Egypt', 'filename': 'antoniades-gardens.jpg'},
        {'query': 'Montazah Gardens Alexandria Egypt', 'filename': 'montazah-gardens.jpg'},
        {'query': 'Fouad Street Alexandria Egypt', 'filename': 'fouad-street.jpg'},
        {'query': 'Ali Hindi Cafe Alexandria', 'filename': 'ali-hindi-cafe.jpg'},
    ]
}

def download_image(query, category, filename):
    """Download image from Unsplash Source API"""
    encoded_query = quote(query)
    url = f'https://source.unsplash.com/1920x1080/?{encoded_query}'
    
    filepath = f'images/{category}/{filename}'
    
    try:
        print(f'Downloading: {query}...')
        response = requests.get(url, stream=True, timeout=30)
        response.raise_for_status()
        
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f'✅ Saved: {filepath}')
        return True
    except Exception as e:
        print(f'❌ Error downloading {query}: {e}')
        return False

def main():
    print('🚀 Starting image download...\n')
    
    total = sum(len(places[cat]) for cat in places)
    downloaded = 0
    
    for category, items in places.items():
        print(f'\n📁 Category: {category}')
        print('-' * 50)
        
        for item in items:
            if download_image(item['query'], category, item['filename']):
                downloaded += 1
            print()  # Empty line for readability
    
    print(f'\n✨ Done! Downloaded {downloaded}/{total} images')

if __name__ == '__main__':
    main()

