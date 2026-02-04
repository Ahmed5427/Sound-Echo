# 🔊 Sound Beacon Demo - Ultrasonic Audio Control

Control your laptop with your phone using **ultrasonic audio frequencies** - no WiFi, Bluetooth, or internet required!

This system uses near-ultrasonic sound (18-19 kHz) to transmit commands from a phone to a laptop through the air. It's based on FSK (Frequency Shift Keying) modulation, similar to how modems worked in the 1980s.

## 🎯 Features

- ✅ **No network required** - Works through sound waves only
- ✅ **Cross-platform** - Supports Windows, macOS, and Linux
- ✅ **4 control commands** - Calculator, Notepad, Browser, File Explorer
- ✅ **Range: 1-3 meters** - Works across typical room distances
- ✅ **Near-ultrasonic** - Uses 18-19 kHz (mostly inaudible to adults)
- ✅ **Simple setup** - HTML file for phone, Python script for laptop

## 📁 Project Structure

```
sound-beacon-demo/
├── sender.html          # Phone controller (runs in browser)
├── receiver.py          # Laptop listener (Python script)
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🔧 How It Works

### Technical Overview

**Audio Encoding (FSK - Frequency Shift Keying)**
- Binary `0` = 18,000 Hz (18 kHz)
- Binary `1` = 19,000 Hz (19 kHz)
- Bit duration = 50ms per bit
- Sampling rate = 44,100 Hz

**Protocol Structure**
```
[Start Marker: 10101010] + [Command: 8 bits] + [End Marker: 01010101]
```

**Commands**
- `00000001` = Open Calculator 📱
- `00000010` = Open Notepad 📝
- `00000011` = Open Browser 🌐
- `00000100` = Open Files 📁

### Example Transmission

When you press "Open Calculator":
```
10101010 00000001 01010101
(Start)  (Calc)   (End)
```

Each bit is transmitted as a 50ms tone at either 18 kHz or 19 kHz, with 100ms silence between bits.

## 🚀 Setup Instructions

### 1️⃣ Laptop Setup (Receiver)

#### Step 1: Install Python

Make sure you have Python 3.6+ installed:

```bash
python3 --version
```

#### Step 2: Install System Dependencies

**On macOS:**
```bash
brew install portaudio
```

**On Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install portaudio19-dev python3-pyaudio
```

**On Windows:**
- No additional system packages needed

**Note for Python 3.13+ users:**
If you encounter build errors with numpy, install setuptools first:
```bash
pip install --upgrade setuptools
pip install -r requirements.txt
```

#### Step 3: Install Python Dependencies

```bash
cd sound-beacon-demo
pip install -r requirements.txt
```

Or install manually:
```bash
pip install pyaudio numpy
```

**If you get errors on Windows with Python 3.13:**
```bash
# First install setuptools
pip install --upgrade setuptools

# Then install dependencies
pip install -r requirements.txt
```

#### Step 4: Run the Receiver

```bash
python3 receiver.py
```

You should see:
```
==================================================
  SOUND BEACON RECEIVER v1.0
  Ultrasonic Audio Command System
==================================================

🔊 Sound Beacon Receiver
Platform: Darwin
Sample Rate: 44100 Hz
...
🎧 Listening for sound beacons...
Press Ctrl+C to stop
```

**Important:** Grant microphone permissions when prompted!

### 2️⃣ Phone Setup (Sender)

#### Step 1: Open sender.html

**Option A: Direct File Access**
1. Transfer `sender.html` to your phone (email, cloud, AirDrop, etc.)
2. Open it in your mobile browser (Safari, Chrome, etc.)

**Option B: Local Server**
1. On laptop, start a simple server:
   ```bash
   # Python 3
   python3 -m http.server 8000

   # Or Python 2
   python -m SimpleHTTPServer 8000
   ```
2. Find your laptop's IP address:
   - macOS/Linux: `ifconfig | grep inet`
   - Windows: `ipconfig`
3. On phone browser, navigate to: `http://[LAPTOP_IP]:8000/sender.html`

**Option C: File Manager**
1. Simply open `sender.html` directly from your phone's file manager

#### Step 2: Prepare Your Phone

1. **Maximize volume** - Set phone volume to maximum
2. **Grant audio permissions** - Allow the browser to use audio
3. **Keep screen on** - Prevent the phone from sleeping

## 🎮 Usage

1. **Start the receiver on your laptop:**
   ```bash
   python3 receiver.py
   ```

2. **Open sender.html on your phone browser**

3. **Position your phone:**
   - Hold phone 1-3 meters from laptop
   - Point phone speaker toward laptop microphone
   - Avoid obstacles between devices

4. **Tap a command button:**
   - 📱 Open Calculator
   - 📝 Open Notepad
   - 🌐 Open Browser
   - 📁 Open Files

5. **Watch the laptop receiver output:**
   ```
   🎯 Start marker detected!
   📋 Received command: 00000001 (calculator)
   ⚡ Executing: calculator
   ✅ Successfully executed: calculator
   ```

## 🧪 Testing Steps

### Basic Functionality Test

1. ✅ **Audio Output Test**
   - Open sender.html on phone
   - Tap "Open Calculator"
   - You should hear a faint high-pitched sound (or nothing if above your hearing range)

2. ✅ **Receiver Detection Test**
   - Run receiver.py on laptop
   - Verify "Listening for sound beacons..." appears
   - Check microphone permissions are granted

3. ✅ **End-to-End Test**
   - Position phone 1-2 meters from laptop
   - Tap each button and verify corresponding app opens:
     - Calculator opens
     - Notepad/TextEdit opens
     - Browser opens
     - File Explorer/Finder opens

4. ✅ **Range Test**
   - Test at 1 meter (should work reliably)
   - Test at 2 meters (should work)
   - Test at 3 meters (may work depending on environment)

5. ✅ **Noise Handling Test**
   - Try with background music playing
   - System should ignore non-matching frequencies

### Expected Behavior

- ✅ Commands execute within 1-2 seconds of button press
- ✅ Duplicate commands ignored (2-second debounce)
- ✅ Clear status messages in receiver console
- ✅ Visual feedback on sender (button animation)

## 🐛 Troubleshooting

### Phone Issues

**Problem: No sound when pressing buttons**
- ✅ Check phone volume (must be at maximum)
- ✅ Make sure browser has audio permissions
- ✅ Try a different browser (Chrome, Safari, Firefox)
- ✅ Check browser console for errors (developer tools)

**Problem: Button shows "Error sending command"**
- ✅ Refresh the page
- ✅ Make sure you tapped the button (audio context needs user interaction)
- ✅ Check browser audio support

### Laptop Issues

**Problem: "PyAudio not installed"**
```bash
# On macOS
brew install portaudio
pip install pyaudio

# On Linux
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio

# On Windows
pip install pipwin
pipwin install pyaudio
```

**Problem: "Cannot import 'setuptools.build_meta'" (Python 3.13+)**
This happens when numpy tries to build from source without setuptools:
```bash
# Solution: Install setuptools first
pip install --upgrade setuptools

# Then install requirements
pip install -r requirements.txt
```

**Problem: "Error initializing audio"**
- ✅ Check microphone is connected and enabled
- ✅ Grant microphone permissions to Terminal/Python
  - **macOS:** System Preferences → Security & Privacy → Microphone
  - **Windows:** Settings → Privacy → Microphone
  - **Linux:** Check PulseAudio/ALSA settings
- ✅ Try a different microphone
- ✅ Close other apps using microphone (Zoom, Discord, etc.)

**Problem: Receiver doesn't detect commands**
- ✅ Increase phone volume to maximum
- ✅ Move phone closer (try 0.5 meters first)
- ✅ Point phone speaker directly at laptop microphone
- ✅ Reduce background noise
- ✅ Test phone speakers (play music to verify they work)
- ✅ Check if laptop can hear high frequencies:
  ```bash
  # Record 5 seconds and check
  # On macOS
  sox -d test.wav trim 0 5
  ```

**Problem: Wrong application opens or no application opens**
- ✅ Check platform-specific commands in receiver.py
- ✅ Verify the application is installed:
  - Calculator: `calc.exe` (Windows), Calculator.app (macOS), gnome-calculator (Linux)
  - Notepad: `notepad.exe` (Windows), TextEdit.app (macOS), gedit (Linux)
  - Browser: Chrome, Firefox, Safari, Edge
  - Files: Explorer (Windows), Finder (macOS), Nautilus (Linux)

**Problem: "Start marker detected" but no command executes**
- ✅ Try moving phone slightly closer
- ✅ Hold phone steady during transmission
- ✅ Increase phone volume
- ✅ Reduce background noise

### Performance Issues

**Problem: Inconsistent detection**
- ✅ Use in a quieter environment
- ✅ Adjust `DETECTION_THRESHOLD` in receiver.py (try 2.5 or 4.0)
- ✅ Adjust `FREQ_TOLERANCE` in receiver.py (try 300 or 400)
- ✅ Check phone speaker quality (some phones have poor ultrasonic response)

**Problem: Too many false detections**
- ✅ Increase `DETECTION_THRESHOLD` (default: 3.0 → try 4.0)
- ✅ Reduce background noise
- ✅ Move away from computers/electronics that might emit high-frequency noise

## 🔬 Advanced Configuration

### Adjusting Detection Sensitivity

Edit `receiver.py`:

```python
# More sensitive (detects weaker signals)
DETECTION_THRESHOLD = 2.0
FREQ_TOLERANCE = 300

# Less sensitive (reduces false positives)
DETECTION_THRESHOLD = 4.0
FREQ_TOLERANCE = 150
```

### Changing Frequencies

If 18-19 kHz doesn't work well with your hardware:

**sender.html:**
```javascript
const FREQ_ZERO = 17000;  // Lower frequencies
const FREQ_ONE = 18000;
```

**receiver.py:**
```python
FREQ_ZERO = 17000
FREQ_ONE = 18000
```

### Adding Custom Commands

1. **Define new command in sender.html:**
```javascript
const COMMANDS = {
    1: '00000001', // Calculator
    2: '00000010', // Notepad
    3: '00000011', // Browser
    4: '00000100', // Files
    5: '00000101', // Your custom command
};
```

2. **Add button in HTML:**
```html
<button class="beacon-button" onclick="sendCommand(5)">
    <span>🎵</span>
    <span>Open Spotify</span>
</button>
```

3. **Handle command in receiver.py:**
```python
COMMANDS = {
    '00000001': 'calculator',
    '00000010': 'notepad',
    '00000011': 'browser',
    '00000100': 'files',
    '00000101': 'spotify',  # New command
}

# Add execution function
def _open_spotify(self):
    if self.platform == 'Darwin':
        subprocess.Popen(['open', '-a', 'Spotify'])
    # ... add other platforms
```

## 📊 Technical Details

### Why 18-19 kHz?

- **Near-ultrasonic range:** Most adults can't hear above 17-18 kHz
- **Good speaker support:** Most phone speakers can reproduce up to 20 kHz
- **Low interference:** Few natural sounds in this range
- **Reasonable range:** Good compromise between frequency and transmission distance

### Frequency Detection Algorithm

1. Capture audio chunk (2048 samples)
2. Apply Hamming window (reduces spectral leakage)
3. Perform FFT (Fast Fourier Transform)
4. Find peak in 17-20 kHz range
5. Check if peak is 3x higher than average (signal vs. noise)
6. Classify as '0' (18 kHz) or '1' (19 kHz) based on frequency

### Protocol Design

- **Start marker (10101010):** Alternating pattern easy to detect
- **8-bit command:** 256 possible commands (using 4)
- **End marker (01010101):** Confirms complete transmission
- **100ms silence:** Helps receiver distinguish between bits

### Limitations

- **Range:** 1-3 meters (limited by speaker power and microphone sensitivity)
- **Speed:** ~1 second per command (due to 50ms bit duration)
- **Noise sensitivity:** Struggles in very noisy environments
- **Hardware dependent:** Phone speaker and laptop microphone quality matters
- **One-way:** Laptop cannot send acknowledgment back

## 🌐 Cross-Platform Notes

### Windows
- ✅ Works with default audio devices
- ✅ Calculator, Notepad, Explorer, Chrome/Firefox/Edge
- ⚠️ May need to install PyAudio via pipwin

### macOS
- ✅ Works great with built-in microphone
- ✅ Calculator, TextEdit, Finder, Safari/Chrome
- ⚠️ Requires microphone permissions (System Preferences)
- ⚠️ Need to install portaudio via Homebrew

### Linux
- ✅ Works with PulseAudio/ALSA
- ✅ Multiple calculator options (gnome-calculator, kcalc, xcalc)
- ✅ Multiple editor options (gedit, kate, mousepad)
- ⚠️ Requires portaudio19-dev system package
- ⚠️ May need to configure default microphone

## 🎓 Educational Value

This project demonstrates:

- **Digital signal processing:** FFT, frequency detection
- **Audio encoding:** FSK (Frequency Shift Keying)
- **Protocol design:** Start/stop markers, error detection
- **Web Audio API:** JavaScript audio generation
- **Cross-platform development:** Python subprocess handling
- **Real-world physics:** Sound wave propagation, ultrasonic frequencies

## 🔐 Security Notes

This is a **demonstration project** for educational purposes. In a real-world scenario:

- ⚠️ No authentication - Anyone can send commands
- ⚠️ Limited command set - Only opens applications
- ⚠️ No encryption - Commands are sent in plain binary
- ⚠️ Debouncing only - Minimal protection against replay attacks

**Do not use this for security-critical applications!**

## 🚀 Future Enhancements

Possible improvements:

1. **Two-way communication** - Laptop acknowledges commands
2. **Error correction** - Add parity bits or checksums
3. **Longer commands** - Support text input, not just app launching
4. **Multiple channels** - Use more frequencies for parallel data
5. **Encryption** - Add basic security layer
6. **Auto-calibration** - Adjust detection thresholds based on environment
7. **Visual feedback** - Show signal strength in sender UI
8. **Recording mode** - Record and playback command sequences

## 📝 License

This project is provided as-is for educational purposes. Feel free to modify and experiment!

## 🙏 Credits

Inspired by:
- Classic FSK modems (Bell 103/202)
- Google Tone (discontinued)
- Chirp.io data-over-sound technology
- Ultrasonic payment systems

## 📧 Support

Having issues? Check:

1. **Troubleshooting section above** - Most issues covered here
2. **GitHub Issues** - Search for similar problems
3. **Browser console** - Check for JavaScript errors
4. **Python output** - Look for detailed error messages

---

**Happy experimenting! 🎵🔊📱💻**

*Made with ❤️ for the maker community*
