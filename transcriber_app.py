import tkinter as tk
from tkinter import scrolledtext, ttk
import threading
import pyaudio
import wave
from faster_whisper import WhisperModel
import os
import tempfile
from datetime import datetime


class TranscriberApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Audio Transcriber")
        self.root.geometry("800x600")

        # Audio recording settings
        self.chunk = 1024
        self.sample_format = pyaudio.paInt16
        self.channels = 1
        self.fs = 16000
        self.recording = False
        self.frames = []
        self.audio = pyaudio.PyAudio()

        # Load Whisper model
        self.model = None
        self.model_loaded = False

        # Recording indicator animation
        self.recording_animation_active = False

        self.setup_ui()

    def setup_ui(self):
        # Modern color palette
        self.colors = {
            'primary': '#2563eb',      # Modern blue
            'primary_hover': '#1d4ed8',
            'success': '#10b981',      # Green
            'danger': '#ef4444',       # Red
            'warning': '#f59e0b',      # Orange
            'bg_main': '#f8fafc',      # Light gray
            'bg_card': '#ffffff',
            'text_primary': '#1e293b',
            'text_secondary': '#64748b',
            'border': '#e2e8f0'
        }

        # Configure root window
        self.root.configure(bg=self.colors['bg_main'])

        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')

        # Configure modern button styles
        style.configure('Primary.TButton',
                       background=self.colors['primary'],
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none',
                       padding=(20, 10),
                       font=('Segoe UI', 10, 'bold'))

        style.map('Primary.TButton',
                 background=[('active', self.colors['primary_hover']),
                           ('disabled', '#94a3b8')])

        style.configure('Success.TButton',
                       background=self.colors['success'],
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none',
                       padding=(20, 10),
                       font=('Segoe UI', 10, 'bold'))

        style.map('Success.TButton',
                 background=[('active', '#059669'),
                           ('disabled', '#94a3b8')])

        style.configure('Danger.TButton',
                       background=self.colors['danger'],
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none',
                       padding=(20, 10),
                       font=('Segoe UI', 10, 'bold'))

        style.map('Danger.TButton',
                 background=[('active', '#dc2626'),
                           ('disabled', '#94a3b8')])

        style.configure('Secondary.TButton',
                       background='white',
                       foreground=self.colors['text_primary'],
                       borderwidth=1,
                       focuscolor='none',
                       padding=(20, 10),
                       font=('Segoe UI', 10))

        style.map('Secondary.TButton',
                 background=[('active', self.colors['bg_main']),
                           ('disabled', '#e2e8f0')])

        # Configure frame styles
        style.configure('Card.TFrame',
                       background=self.colors['bg_card'],
                       relief='flat')

        style.configure('TFrame',
                       background=self.colors['bg_main'])

        # Configure label styles
        style.configure('Title.TLabel',
                       background=self.colors['bg_main'],
                       foreground=self.colors['text_primary'],
                       font=('Segoe UI', 24, 'bold'))

        style.configure('TLabel',
                       background=self.colors['bg_main'],
                       foreground=self.colors['text_secondary'],
                       font=('Segoe UI', 10))

        style.configure('Status.TLabel',
                       background=self.colors['bg_card'],
                       foreground=self.colors['text_secondary'],
                       font=('Segoe UI', 11),
                       padding=10)

        # Configure combobox
        style.configure('TCombobox',
                       fieldbackground='white',
                       background='white',
                       borderwidth=1,
                       relief='solid')

        # Configure labelframe
        style.configure('Card.TLabelframe',
                       background=self.colors['bg_card'],
                       foreground=self.colors['text_primary'],
                       borderwidth=1,
                       relief='solid',
                       font=('Segoe UI', 11, 'bold'))

        style.configure('Card.TLabelframe.Label',
                       background=self.colors['bg_card'],
                       foreground=self.colors['text_primary'],
                       font=('Segoe UI', 11, 'bold'))

        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)

        # Title
        title_label = ttk.Label(
            main_frame,
            text="🎙️ Audio Transcriber",
            style='Title.TLabel'
        )
        title_label.grid(row=0, column=0, pady=(0, 20))

        # Control panel in card
        control_card = ttk.Frame(main_frame, style='Card.TFrame', padding="20")
        control_card.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))

        # Model selection row
        model_row = ttk.Frame(control_card, style='Card.TFrame')
        model_row.pack(fill=tk.X, pady=(0, 15))

        ttk.Label(model_row, text="Model:",
                 background=self.colors['bg_card'],
                 foreground=self.colors['text_primary'],
                 font=('Segoe UI', 10, 'bold')).pack(side=tk.LEFT, padx=(0, 10))

        self.model_var = tk.StringVar(value="base")
        model_combo = ttk.Combobox(
            model_row,
            textvariable=self.model_var,
            values=["tiny", "base", "small", "medium", "large"],
            state="readonly",
            width=12,
            font=('Segoe UI', 10)
        )
        model_combo.pack(side=tk.LEFT, padx=(0, 10))

        # Load model button
        self.load_btn = ttk.Button(
            model_row,
            text="Load Model",
            command=self.load_model,
            style='Primary.TButton'
        )
        self.load_btn.pack(side=tk.LEFT)

        # Recording controls row
        record_row = ttk.Frame(control_card, style='Card.TFrame')
        record_row.pack(fill=tk.X)

        # Record button with visual indicator
        record_container = ttk.Frame(record_row, style='Card.TFrame')
        record_container.pack(side=tk.LEFT, padx=(0, 10))

        # Recording indicator (hidden by default)
        self.recording_indicator = tk.Canvas(
            record_container,
            width=12,
            height=12,
            bg=self.colors['bg_card'],
            highlightthickness=0
        )
        self.recording_indicator.pack(side=tk.LEFT, padx=(0, 8))
        self.recording_dot = self.recording_indicator.create_oval(
            2, 2, 10, 10,
            fill=self.colors['danger'],
            outline=''
        )
        self.recording_indicator.pack_forget()  # Hide initially

        self.record_btn = ttk.Button(
            record_container,
            text="⏺  Start Recording",
            command=self.toggle_recording,
            state=tk.DISABLED,
            style='Success.TButton'
        )
        self.record_btn.pack(side=tk.LEFT)

        # Status card
        status_card = ttk.Frame(main_frame, style='Card.TFrame')
        status_card.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 15))

        self.status_label = ttk.Label(
            status_card,
            text="Ready - Please load a model first",
            style='Status.TLabel'
        )
        self.status_label.pack(fill=tk.X)

        # Transcript display
        transcript_frame = ttk.LabelFrame(
            main_frame,
            text="📝 Transcript",
            style='Card.TLabelframe',
            padding="15"
        )
        transcript_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 15))
        transcript_frame.columnconfigure(0, weight=1)
        transcript_frame.rowconfigure(0, weight=1)

        self.transcript_text = scrolledtext.ScrolledText(
            transcript_frame,
            wrap=tk.WORD,
            width=80,
            height=20,
            font=('Segoe UI', 11),
            borderwidth=0,
            highlightthickness=0,
            background='white',
            foreground=self.colors['text_primary'],
            relief='flat'
        )
        self.transcript_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure text tags for timestamps
        self.transcript_text.tag_config('timestamp',
                                       foreground=self.colors['text_secondary'],
                                       font=('Segoe UI', 9))

        # Bottom action buttons in a card
        action_card = ttk.Frame(main_frame, style='Card.TFrame', padding="15")
        action_card.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        # Left side - Clear button
        clear_btn = ttk.Button(
            action_card,
            text="🗑️  Clear",
            command=self.clear_transcript,
            style='Secondary.TButton'
        )
        clear_btn.pack(side=tk.LEFT)

        # Right side - Generate and Save buttons
        right_buttons = ttk.Frame(action_card, style='Card.TFrame')
        right_buttons.pack(side=tk.RIGHT)

        generate_btn = ttk.Button(
            right_buttons,
            text="📄  Generate Document",
            command=self.generate_document,
            style='Primary.TButton'
        )
        generate_btn.pack(side=tk.LEFT, padx=(0, 10))

        save_btn = ttk.Button(
            right_buttons,
            text="💾  Save Transcript",
            command=self.save_transcript,
            style='Primary.TButton'
        )
        save_btn.pack(side=tk.LEFT)

    def load_model(self):
        self.load_btn.config(state=tk.DISABLED)
        self.status_label.config(text=f"⏳ Loading {self.model_var.get()} model...")

        def load_in_thread():
            try:
                # faster-whisper uses WhisperModel with device and compute_type parameters
                self.model = WhisperModel(self.model_var.get(), device="cpu", compute_type="int8")
                self.model_loaded = True
                self.root.after(0, lambda: self.status_label.config(
                    text=f"✅ Model '{self.model_var.get()}' loaded! Ready to record."
                ))
                self.root.after(0, lambda: self.record_btn.config(state=tk.NORMAL))
                self.root.after(0, lambda: self.load_btn.config(state=tk.NORMAL))
            except Exception as e:
                self.root.after(0, lambda: self.status_label.config(
                    text=f"❌ Error: {str(e)}"
                ))
                self.root.after(0, lambda: self.load_btn.config(state=tk.NORMAL))

        thread = threading.Thread(target=load_in_thread)
        thread.start()

    def toggle_recording(self):
        if not self.recording:
            self.start_recording()
        else:
            self.stop_recording()

    def animate_recording_indicator(self):
        """Animate the recording indicator with pulsing effect"""
        if self.recording_animation_active:
            # Toggle opacity by changing fill color
            current_fill = self.recording_indicator.itemcget(self.recording_dot, 'fill')
            if current_fill == self.colors['danger']:
                self.recording_indicator.itemconfig(self.recording_dot, fill='#fca5a5')
            else:
                self.recording_indicator.itemconfig(self.recording_dot, fill=self.colors['danger'])
            # Schedule next animation frame
            self.root.after(500, self.animate_recording_indicator)

    def start_recording(self):
        self.recording = True
        self.frames = []
        self.record_btn.config(text="⏹  Stop Recording", style='Danger.TButton')
        self.status_label.config(text="🎙️ Recording...")

        # Show and animate recording indicator
        self.recording_indicator.pack(side=tk.LEFT, padx=(0, 8))
        self.recording_animation_active = True
        self.animate_recording_indicator()

        def record():
            try:
                stream = self.audio.open(
                    format=self.sample_format,
                    channels=self.channels,
                    rate=self.fs,
                    frames_per_buffer=self.chunk,
                    input=True
                )

                while self.recording:
                    data = stream.read(self.chunk)
                    self.frames.append(data)

                stream.stop_stream()
                stream.close()

                # Transcribe after recording stops
                self.root.after(0, self.transcribe_audio)

            except Exception as e:
                self.root.after(0, lambda: self.status_label.config(
                    text=f"❌ Recording error: {str(e)}"
                ))
                self.recording = False
                self.recording_animation_active = False
                self.root.after(0, lambda: self.recording_indicator.pack_forget())
                self.root.after(0, lambda: self.record_btn.config(
                    text="⏺  Start Recording",
                    style='Success.TButton'
                ))

        thread = threading.Thread(target=record)
        thread.start()

    def stop_recording(self):
        self.recording = False

        # Stop animation and hide indicator
        self.recording_animation_active = False
        self.recording_indicator.pack_forget()

        self.record_btn.config(text="⏺  Start Recording", state=tk.DISABLED, style='Success.TButton')
        self.status_label.config(text="⚙️ Processing audio...")

    def transcribe_audio(self):
        if not self.frames:
            self.status_label.config(text="⚠️ No audio recorded")
            self.record_btn.config(state=tk.NORMAL)
            return

        def transcribe_in_thread():
            try:
                # Save audio to temporary file
                temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
                temp_filename = temp_file.name
                temp_file.close()

                wf = wave.open(temp_filename, 'wb')
                wf.setnchannels(self.channels)
                wf.setsampwidth(self.audio.get_sample_size(self.sample_format))
                wf.setframerate(self.fs)
                wf.writeframes(b''.join(self.frames))
                wf.close()

                # Transcribe with faster-whisper
                # Returns a tuple of (segments, info)
                segments, info = self.model.transcribe(temp_filename, beam_size=5)

                # Combine all segments into a single transcription
                transcription = " ".join([segment.text for segment in segments])

                # Clean up temp file
                os.unlink(temp_filename)

                # Update UI with styled timestamp
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                def update_transcript():
                    # Insert timestamp with tag
                    self.transcript_text.insert(tk.END, f"[{timestamp}]\n", 'timestamp')
                    # Insert transcription
                    self.transcript_text.insert(tk.END, f"{transcription}\n\n")
                    self.transcript_text.see(tk.END)

                self.root.after(0, update_transcript)
                self.root.after(0, lambda: self.status_label.config(
                    text="✅ Transcription complete! Ready to record."
                ))
                self.root.after(0, lambda: self.record_btn.config(state=tk.NORMAL))

            except Exception as e:
                self.root.after(0, lambda: self.status_label.config(
                    text=f"❌ Transcription error: {str(e)}"
                ))
                self.root.after(0, lambda: self.record_btn.config(state=tk.NORMAL))

        thread = threading.Thread(target=transcribe_in_thread)
        thread.start()

    def clear_transcript(self):
        self.transcript_text.delete(1.0, tk.END)
        self.status_label.config(text="🗑️ Transcript cleared")

    def generate_document(self):
        """Extract only the text content (without timestamps) to a clean document"""
        content = self.transcript_text.get(1.0, tk.END).strip()
        if not content:
            self.status_label.config(text="⚠️ No content to generate")
            return

        # Extract only the transcribed text, removing timestamps
        lines = content.split('\n')
        text_only = []
        for line in lines:
            # Skip timestamp lines (format: [YYYY-MM-DD HH:MM:SS])
            if line.strip() and not (line.startswith('[') and line.endswith(']')):
                text_only.append(line)

        if not text_only:
            self.status_label.config(text="⚠️ No text content found")
            return

        # Join all text with proper spacing
        clean_text = '\n'.join(text_only)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"generated_text_{timestamp}.txt"

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(clean_text)
            self.status_label.config(text=f"📄 Generated: {filename}")
        except Exception as e:
            self.status_label.config(text=f"❌ Generation error: {str(e)}")

    def save_transcript(self):
        content = self.transcript_text.get(1.0, tk.END).strip()
        if not content:
            self.status_label.config(text="⚠️ No transcript to save")
            return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"transcript_{timestamp}.txt"

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            self.status_label.config(text=f"💾 Saved to {filename}")
        except Exception as e:
            self.status_label.config(text=f"❌ Save error: {str(e)}")

    def on_closing(self):
        self.recording = False
        self.audio.terminate()
        self.root.destroy()


def main():
    root = tk.Tk()
    app = TranscriberApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()
