# 🎙️ Audio Transcriber with Faster-Whisper

A modern, cross-platform desktop application that records audio from your microphone and transcribes it to text using Faster-Whisper, an efficient implementation of OpenAI's Whisper model.

## ✨ Features

- **🎨 Modern UI**: Clean, professional interface with animated recording indicators
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Real-time transcription**: Records audio and converts speech to text
- **Multiple model sizes**: Choose from tiny, base, small, medium, or large Whisper models
- **Timestamped transcripts**: Each transcription is saved with a timestamp
- **📄 Generate Document**: Extract clean text without timestamps
- **💾 Save functionality**: Export your transcripts to text files
- **Visual feedback**: Pulsing recording indicator and color-coded status messages

## 📋 Requirements

- **Python 3.9 - 3.12** (Python 3.13 not yet supported by some dependencies)
- **uv** (Python package installer - faster than pip)
- **Microphone** (built-in or external)
- **Windows 10/11** (or macOS/Linux)

## 🚀 Installation Guide for Windows

Follow these steps carefully to set up the Audio Transcriber on Windows:

### Step 1: Install Python

1. **Download Python 3.12** (recommended for best compatibility):
   - Visit: https://www.python.org/downloads/
   - Download **Python 3.12.x** (latest 3.12 version)
   - ⚠️ **Important**: During installation, check **"Add Python to PATH"**

2. **Verify Python installation**:
   - Open **Command Prompt** (press `Win + R`, type `cmd`, press Enter)
   - Type: `python --version`
   - You should see: `Python 3.12.x`

### Step 2: Install uv Package Manager

uv is a fast Python package installer that makes setup much easier.

1. **Open PowerShell as Administrator**:
   - Press `Win + X`
   - Click **"Windows PowerShell (Admin)"** or **"Terminal (Admin)"**

2. **Install uv**:
   ```powershell
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

3. **Restart your terminal** (close and reopen PowerShell)

4. **Verify uv installation**:
   ```powershell
   uv --version
   ```

**Alternative method** (if the above doesn't work):
```powershell
pip install uv
```

### Step 3: Download the Project

1. **Download the project**:
   - Download the ZIP file from GitHub or your source
   - Extract to a folder (e.g., `C:\Users\YourName\whisper_recorder`)

2. **Navigate to the project folder**:
   ```cmd
   cd C:\Users\YourName\whisper_recorder
   ```

### Step 4: Install Dependencies

1. **Install all dependencies using uv**:
   ```cmd
   uv sync
   ```

   This command will:
   - Create a virtual environment in `.venv` folder
   - Install Python dependencies (faster-whisper, pyaudio, numpy)
   - Set up everything automatically

2. **Wait for installation to complete** (may take 2-5 minutes on first run)

### Step 5: Configure Microphone Access

1. **Check Windows microphone permissions**:
   - Open **Settings** → **Privacy & Security** → **Microphone**
   - Ensure **"Microphone access"** is turned **ON**
   - Allow desktop apps to access your microphone

2. **Test your microphone**:
   - Right-click the speaker icon in taskbar
   - Click **"Sound settings"**
   - Under **Input**, speak and check if the blue bar moves

### Step 6: Run the Application

**Option A: Using the batch file (Easiest)**
```cmd
run.bat
```

**Option B: Using uv command**
```cmd
uv run whisper-recorder
```

**Option C: Using Python directly**
```cmd
uv run python transcriber_app.py
```

The application window should open with the modern interface!

## 📖 Installation for Other Operating Systems

<details>
<summary><b>macOS Installation</b></summary>

### Step 1: Install Python
```bash
# Using Homebrew
brew install python@3.12
```

### Step 2: Install uv
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Step 3: Install PortAudio (required for audio)
```bash
brew install portaudio
```

### Step 4: Install dependencies
```bash
cd /path/to/whisper_recorder
uv sync
```

### Step 5: Run
```bash
./run.sh
# or
uv run whisper-recorder
```
</details>

<details>
<summary><b>Linux Installation</b></summary>

### Step 1: Install Python (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.12 python3.12-venv
```

### Step 2: Install uv
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Step 3: Install PortAudio
```bash
sudo apt install portaudio19-dev
```

### Step 4: Install dependencies
```bash
cd /path/to/whisper_recorder
uv sync
```

### Step 5: Run
```bash
./run.sh
# or
uv run whisper-recorder
```
</details>

## 🎯 How to Use the Application

### First Time Setup

1. **Select a Whisper Model**:
   - Use the dropdown to choose a model size
   - **Recommended for beginners**: Start with **"base"** model
   - Balance between speed and accuracy

2. **Load the Model**:
   - Click **"Load Model"** button
   - ⏳ **First time**: Model downloads from internet (1-5 minutes depending on size)
   - ✅ **Subsequent times**: Loads instantly from cache
   - Wait for status message: "✅ Model loaded! Ready to record."

### Recording and Transcribing

3. **Start Recording**:
   - Click **"⏺ Start Recording"** button (turns red)
   - 🔴 You'll see a pulsing red indicator
   - Speak clearly into your microphone

4. **Stop Recording**:
   - Click **"⏹ Stop Recording"** button
   - ⚙️ Processing begins automatically
   - Wait for transcription to complete

5. **View Results**:
   - ✅ Transcription appears with timestamp
   - Each recording session is timestamped: `[2024-01-17 14:30:45]`
   - Text appears below the timestamp

### Managing Transcripts

6. **Clear Transcript**:
   - Click **"🗑️ Clear"** to remove all text from the display
   - This does NOT delete saved files

7. **Generate Clean Document**:
   - Click **"📄 Generate Document"**
   - Creates a clean text file with ONLY the transcribed text
   - Removes all timestamps
   - Saves as `generated_text_YYYYMMDD_HHMMSS.txt`

8. **Save Full Transcript**:
   - Click **"💾 Save Transcript"**
   - Saves complete transcript WITH timestamps
   - Saves as `transcript_YYYYMMDD_HHMMSS.txt`
   - Files saved in the project folder

## 📊 Model Selection Guide

Choose the right model for your needs:

| Model | Speed | Accuracy | RAM Usage | Best For |
|-------|-------|----------|-----------|----------|
| **tiny** | ⚡⚡⚡⚡⚡ | ⭐⭐ | ~1GB | Quick notes, testing |
| **base** | ⚡⚡⚡⚡ | ⭐⭐⭐ | ~1GB | **Most users** (recommended) |
| **small** | ⚡⚡⚡ | ⭐⭐⭐⭐ | ~2GB | Better accuracy needed |
| **medium** | ⚡⚡ | ⭐⭐⭐⭐⭐ | ~5GB | Professional use |
| **large** | ⚡ | ⭐⭐⭐⭐⭐ | ~10GB | Maximum accuracy |

**Recommendation**: Start with **"base"** model for the best balance of speed and accuracy.

## 💡 Tips for Best Results

### Recording Quality
- 🎤 Speak clearly and at a moderate pace
- 🔇 Minimize background noise (close windows, turn off fans)
- 🎧 Use a quality microphone if possible
- 📏 Keep microphone 6-12 inches from your mouth
- 🗣️ Avoid mumbling or speaking too quickly

### Model Usage
- ⏱️ First model load downloads from internet (be patient)
- 💾 Models are cached locally for instant future use
- 🔄 You can switch models anytime without restarting
- 📦 Model files stored in: `~/.cache/huggingface/`

### File Management
- 📁 Transcripts save to the project folder
- 🔍 Look for `transcript_*.txt` and `generated_text_*.txt` files
- 📝 Use "Generate Document" for clean text (no timestamps)
- 💾 Use "Save Transcript" to keep timestamps

## 🔧 Troubleshooting

### Windows-Specific Issues

<details>
<summary><b>Python not found / Python command doesn't work</b></summary>

**Solution**:
1. Reinstall Python from python.org
2. **IMPORTANT**: Check "Add Python to PATH" during installation
3. Restart Command Prompt
4. Test: `python --version`
</details>

<details>
<summary><b>uv command not found</b></summary>

**Solution**:
1. Close and reopen PowerShell/Command Prompt
2. Try alternative installation: `pip install uv`
3. Verify: `uv --version`
</details>

<details>
<summary><b>No audio input detected</b></summary>

**Solution**:
1. Check Windows microphone permissions:
   - Settings → Privacy & Security → Microphone
   - Turn ON "Microphone access"
   - Allow desktop apps to access microphone
2. Set default microphone:
   - Right-click speaker icon in taskbar
   - Sound settings → Input → Select your microphone
3. Test microphone in Windows settings (speak and watch the bar)
</details>

<details>
<summary><b>PyAudio installation fails</b></summary>

**Solution**:
Windows usually includes PyAudio wheels automatically. If it fails:
1. Try: `uv sync --reinstall`
2. Or manual install: `pip install pyaudio`
3. If still fails, try a prebuilt wheel from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
</details>

<details>
<summary><b>Model download fails or takes forever</b></summary>

**Solution**:
1. Ensure stable internet connection
2. Check firewall/antivirus isn't blocking downloads
3. Models download to: `C:\Users\YourName\.cache\huggingface\`
4. Large models (medium/large) can take 5-10 minutes
5. Try smaller model (base/small) first to test
</details>

<details>
<summary><b>Application window doesn't open</b></summary>

**Solution**:
1. Check if Python Tkinter is installed: `python -m tkinter`
2. Should open a small test window
3. If not, reinstall Python and ensure "tcl/tk" is selected
4. Check error messages in terminal
</details>

<details>
<summary><b>"Access Denied" or "Permission Error"</b></summary>

**Solution**:
1. Don't install in Program Files or protected folders
2. Use a folder in your user directory: `C:\Users\YourName\whisper_recorder`
3. Run Command Prompt as Administrator if needed
4. Check antivirus isn't blocking the application
</details>

### General Issues

<details>
<summary><b>Transcription is inaccurate</b></summary>

**Solution**:
1. Try a larger model (small → medium)
2. Speak more clearly and slowly
3. Reduce background noise
4. Check microphone quality and positioning
5. Ensure microphone volume isn't too low or too high
</details>

<details>
<summary><b>Application is slow/laggy</b></summary>

**Solution**:
1. Try a smaller model (medium → base)
2. Close other applications using CPU/RAM
3. Base model should work well on most computers
4. Large models need powerful computers (16GB+ RAM recommended)
</details>

## ❓ Frequently Asked Questions (FAQ)

<details>
<summary><b>Do I need an internet connection?</b></summary>

**Answer**:
- **First time**: YES - to download the model
- **After that**: NO - models are cached locally
- You can use the app offline once models are downloaded
</details>

<details>
<summary><b>How much disk space do I need?</b></summary>

**Answer**: Depends on model size:
- tiny: ~75 MB
- base: ~150 MB
- small: ~500 MB
- medium: ~1.5 GB
- large: ~3 GB

Plus ~500 MB for Python dependencies
</details>

<details>
<summary><b>Can I use this for languages other than English?</b></summary>

**Answer**: YES! Whisper supports 99+ languages including:
- Spanish, French, German, Italian, Portuguese
- Chinese, Japanese, Korean
- Arabic, Hindi, Russian
- And many more

The model auto-detects the language.
</details>

<details>
<summary><b>Is my audio/data sent to the cloud?</b></summary>

**Answer**: NO! Everything runs locally on your computer:
- Audio is NOT uploaded anywhere
- Transcription happens on your PC
- Your privacy is protected
- Internet only needed for initial model download
</details>

<details>
<summary><b>Can I transcribe audio files instead of recording?</b></summary>

**Answer**: Currently, the app only supports live recording. File transcription is a potential future feature.
</details>

<details>
<summary><b>What's the difference between "Save Transcript" and "Generate Document"?</b></summary>

**Answer**:
- **Save Transcript**: Saves everything including timestamps
  ```
  [2024-01-17 14:30:45]
  Hello world, this is a test.

  [2024-01-17 14:31:22]
  Another recording here.
  ```

- **Generate Document**: Clean text only, no timestamps
  ```
  Hello world, this is a test.
  Another recording here.
  ```
</details>

## 🌟 Why Faster-Whisper?

This project uses [faster-whisper](https://github.com/SYSTRAN/faster-whisper) instead of the original OpenAI Whisper for several advantages:

| Feature | Faster-Whisper | Original Whisper |
|---------|----------------|------------------|
| **Speed** | ⚡ 4x faster | Standard |
| **Memory** | 💾 Lower usage | Higher usage |
| **Compatibility** | ✅ Python 3.9-3.12 | ⚠️ Limited versions |
| **Accuracy** | ⭐ Same quality | ⭐ Same quality |
| **CPU/GPU** | Both supported | Both supported |

**Technical Details**:
- Uses CTranslate2 for efficient inference
- Optimized for production use
- Lower resource consumption
- Better for older/slower computers

## 📞 Support & Contribution

- **Issues**: Report bugs or request features
- **Contributions**: Pull requests welcome
- **Documentation**: Help improve this README

## 📄 License

This project uses Faster-Whisper, which implements OpenAI's Whisper model architecture. Both are released under the MIT License.

---

**Made with ❤️ for the transcription community**

*Happy Transcribing! 🎙️✨*
