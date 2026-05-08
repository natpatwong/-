# pip install mutagen lyricsgenius deep-translator
# coding: utf-8

import os
from mutagen.easyid3 import EasyID3
import lyricsgenius
from deep_translator import GoogleTranslator
import time

# --- [ API Key] ---
GENIUS_ACCESS_TOKEN = 'C263-zje3UAHvnYRNc6QEVQFFN0ak3RqQumTpMxFX_3fdXxRoJe5x00ijvnsw2KS'
FOLDER_PATH = './music'  


genius = lyricsgenius.Genius(GENIUS_ACCESS_TOKEN, 
                             timeout=15,        
                             retries=3)        

def process_mp3_folder(path):
    output_folder = "translated_lyrics"
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    files = [f for f in os.listdir(path) if f.lower().endswith(('.mp3', '.m4a'))]
    
    print(f" Music Files {len(files)} ")

    for filename in files:
        file_path = os.path.join(path, filename)
        
        try:

            audio = EasyID3(file_path)
            song_name = audio.get('title', [filename.replace('.mp3', '')])[0]
            artist_name = audio.get('artist', ['Unknown Artist'])[0]
            
            print(f"\n Founded: {song_name} - {artist_name}")

       
            song = genius.search_song(song_name, artist_name)
            
            if song:
                original_lyrics = song.lyrics
                
                translated_lyrics = GoogleTranslator(source='auto', target='th').translate(original_lyrics)
                
                safe_name = "".join([c for c in song_name if c.isalnum() or c in (' ', '-')]).strip()
                save_path = os.path.join(output_folder, f"{safe_name}.txt")
                
                with open(save_path, "w", encoding="utf-8") as f:
                    f.write(f"เพลง: {song_name}\n")
                    f.write(f"ศิลปิน: {artist_name}\n")
                    f.write("="*30 + "\n")
                    f.write("--- [แปลภาษาไทย] ---\n")
                    f.write(translated_lyrics)
                    f.write("\n\n" + "="*30 + "\n")
                    f.write("--- [Original Lyrics] ---\n")
                    f.write(original_lyrics)

                print(f" Success: {save_path}")
            else:
                print(f" Not found Lyrics: {song_name}")

        except Exception as e:
            print(f" Found Exception {filename}: {e}")
        
        time.sleep(1)

if __name__ == "__main__":
    # 
    if os.path.exists(FOLDER_PATH):
        process_mp3_folder(FOLDER_PATH)
    else:
        print(f" ไม่พบโฟลเดอร์ {FOLDER_PATH} ")