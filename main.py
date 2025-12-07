import tkinter as tk
from moviepy import TextClip, ColorClip, CompositeVideoClip

def generate_video():
    text = text_entry.get("1.0", "end-1c")
    
    if not text.strip():
        status_label.config(text="Please enter some text!", fg="red")
        return

    width, height = 1080, 1920
    duration = 5

    # Background color (white)
    background = ColorClip(size=(width, height), color=(255, 255, 255), duration=duration)

    # Text clip - moviepy 2.0 style
    txt_clip = TextClip(
        text=text,
        font='Arial',
        font_size=70, 
         color =(255,0,0), # Note: font_size not fontsize in 2.0  # Note: text_color not color in 2.0
        size=(width - 100, None),
        method='caption',
        duration=duration
    )

    # Center the text
    txt_clip = txt_clip.with_position(("center", "center"))  # Note: with_position not set_position in 2.0

    # Combine
    final = CompositeVideoClip([background, txt_clip])

    # Output file
    try:
        final.write_videofile("output_tiktok_video.mp4", fps=30)
        status_label.config(text="Video created: output_tiktok_video.mp4", fg="green")
    except Exception as e:
        status_label.config(text=f"Error: {str(e)}", fg="red")

# ------------------------ Tkinter UI ------------------------
root = tk.Tk()
root.title("Text to TikTok Video Generator")
root.geometry("400x500")

label = tk.Label(root, text="Enter Text for Video:", font=("Arial", 14))
label.pack(pady=10)

text_entry = tk.Text(root, wrap="word", height=10, width=40)
text_entry.pack(pady=10)

generate_button = tk.Button(
    root,
    text="Generate Video",
    font=("Arial", 16),
    command=generate_video
)
generate_button.pack(pady=20)

status_label = tk.Label(root, text="", fg="green", font=("Arial", 12))
status_label.pack()

root.mainloop()