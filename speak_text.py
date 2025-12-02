from gtts import gTTS
import pygame
import os
import tempfile

def speak_text(text, language='en', slow=False, save_path=None):
    """
    Đọc văn bản bằng giọng nói hoặc lưu thành file mp3 nếu có save_path.
    """
    try:
        tts = gTTS(text=text, lang=language, slow=slow)

        if save_path:
            # Ghi trực tiếp ra file người dùng chỉ định
            tts.save(save_path)
            print(f" Đã lưu giọng nói tại: {save_path}")
        else:
            # Tạo file tạm để phát qua loa
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as temp_file:
                temp_filename = temp_file.name
                tts.save(temp_filename)

            pygame.mixer.init()
            pygame.mixer.music.load(temp_filename)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)

            pygame.mixer.quit()
            os.remove(temp_filename)
            print(" Đã đọc xong văn bản.")
    except Exception as e:
        print(f" Lỗi khi đọc văn bản: {e}")

def speak_from_file(file_path, language='en', slow=False, save_path=None):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
        speak_text(text, language=language, slow=slow, save_path=save_path)
    except Exception as e:
        print(f" Lỗi khi đọc file: {e}")
