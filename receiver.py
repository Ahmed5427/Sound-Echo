#!/usr/bin/env python3
"""
Sound Beacon Receiver
Listens for ultrasonic audio commands and executes corresponding actions
"""

import numpy as np
import pyaudio
import subprocess
import platform
import time
import sys
from collections import deque

# Audio configuration
SAMPLE_RATE = 44100
CHUNK_SIZE = 2048
FREQ_ZERO = 18000  # 18 kHz for binary 0
FREQ_ONE = 19000   # 19 kHz for binary 1
FREQ_TOLERANCE = 200  # Hz tolerance for frequency detection
DETECTION_THRESHOLD = 3.0  # Peak must be 3x higher than average

# Protocol configuration
START_MARKER = '10101010'
END_MARKER = '01010101'
BIT_DURATION = 0.05  # 50ms per bit
DEBOUNCE_TIME = 2.0  # Ignore repeat commands within 2 seconds

# Command definitions
COMMANDS = {
    '00000001': 'calculator',
    '00000010': 'notepad',
    '00000011': 'browser',
    '00000100': 'files'
}

class SoundBeaconReceiver:
    def __init__(self):
        self.platform = platform.system()
        self.last_command_time = 0
        self.bit_buffer = deque(maxlen=32)  # Buffer for incoming bits
        self.audio = None
        self.stream = None

        print(f"🔊 Sound Beacon Receiver")
        print(f"Platform: {self.platform}")
        print(f"Sample Rate: {SAMPLE_RATE} Hz")
        print(f"Chunk Size: {CHUNK_SIZE} samples")
        print(f"Frequency 0: {FREQ_ZERO} Hz")
        print(f"Frequency 1: {FREQ_ONE} Hz")
        print("=" * 50)

    def initialize_audio(self):
        """Initialize PyAudio stream"""
        try:
            self.audio = pyaudio.PyAudio()

            # Find default input device
            device_info = self.audio.get_default_input_device_info()
            print(f"Using microphone: {device_info['name']}")

            self.stream = self.audio.open(
                format=pyaudio.paFloat32,
                channels=1,
                rate=SAMPLE_RATE,
                input=True,
                frames_per_buffer=CHUNK_SIZE
            )
            print("✅ Audio stream initialized successfully")
            return True

        except Exception as e:
            print(f"❌ Error initializing audio: {e}")
            print("\nTroubleshooting:")
            print("- Make sure your microphone is connected")
            print("- Check microphone permissions in system settings")
            print("- On Linux, you may need to install portaudio19-dev")
            return False

    def detect_frequency(self, audio_data):
        """
        Perform FFT and detect if 18kHz or 19kHz is present
        Returns: '0', '1', or None
        """
        # Apply Hamming window to reduce spectral leakage
        windowed = audio_data * np.hamming(len(audio_data))

        # Perform FFT
        fft = np.fft.rfft(windowed)
        freqs = np.fft.rfftfreq(len(windowed), 1.0 / SAMPLE_RATE)
        magnitudes = np.abs(fft)

        # Focus on frequency range of interest (17-20 kHz)
        freq_mask = (freqs >= 17000) & (freqs <= 20000)
        interested_freqs = freqs[freq_mask]
        interested_mags = magnitudes[freq_mask]

        if len(interested_mags) == 0:
            return None

        # Find peak frequency
        peak_idx = np.argmax(interested_mags)
        peak_freq = interested_freqs[peak_idx]
        peak_mag = interested_mags[peak_idx]

        # Calculate average magnitude for threshold comparison
        avg_mag = np.mean(interested_mags)

        # Check if peak is significant
        if peak_mag < avg_mag * DETECTION_THRESHOLD:
            return None

        # Determine if it's a 0 or 1 based on frequency
        if abs(peak_freq - FREQ_ZERO) < FREQ_TOLERANCE:
            return '0'
        elif abs(peak_freq - FREQ_ONE) < FREQ_TOLERANCE:
            return '1'

        return None

    def find_pattern(self, pattern):
        """Search for a specific bit pattern in the buffer"""
        if len(self.bit_buffer) < len(pattern):
            return False

        # Convert buffer to string and search for pattern
        buffer_str = ''.join(list(self.bit_buffer)[-len(pattern)*2:])
        return pattern in buffer_str

    def extract_command(self):
        """Extract command bits between start and end markers"""
        buffer_str = ''.join(list(self.bit_buffer))

        # Find start marker
        start_idx = buffer_str.find(START_MARKER)
        if start_idx == -1:
            return None

        # Find end marker after start
        end_idx = buffer_str.find(END_MARKER, start_idx + len(START_MARKER))
        if end_idx == -1:
            return None

        # Extract command bits
        command_start = start_idx + len(START_MARKER)
        command_bits = buffer_str[command_start:end_idx]

        # Command should be 8 bits
        if len(command_bits) == 8:
            return command_bits

        return None

    def execute_command(self, command_bits):
        """Execute the appropriate application based on command"""
        # Check debounce
        current_time = time.time()
        if current_time - self.last_command_time < DEBOUNCE_TIME:
            print("⏳ Debouncing... (ignoring repeat command)")
            return

        self.last_command_time = current_time

        # Get command name
        command_name = COMMANDS.get(command_bits)
        if not command_name:
            print(f"❌ Unknown command: {command_bits}")
            return

        print(f"📋 Received command: {command_bits} ({command_name})")
        print(f"⚡ Executing: {command_name}")

        try:
            if command_name == 'calculator':
                self._open_calculator()
            elif command_name == 'notepad':
                self._open_notepad()
            elif command_name == 'browser':
                self._open_browser()
            elif command_name == 'files':
                self._open_files()

            print(f"✅ Successfully executed: {command_name}")

        except Exception as e:
            print(f"❌ Error executing command: {e}")

    def _open_calculator(self):
        """Open calculator application"""
        if self.platform == 'Windows':
            subprocess.Popen(['calc.exe'])
        elif self.platform == 'Darwin':  # macOS
            subprocess.Popen(['open', '-a', 'Calculator'])
        else:  # Linux
            for cmd in ['gnome-calculator', 'kcalc', 'xcalc']:
                try:
                    subprocess.Popen([cmd])
                    return
                except FileNotFoundError:
                    continue
            raise Exception("No calculator application found")

    def _open_notepad(self):
        """Open text editor"""
        if self.platform == 'Windows':
            subprocess.Popen(['notepad.exe'])
        elif self.platform == 'Darwin':  # macOS
            subprocess.Popen(['open', '-a', 'TextEdit'])
        else:  # Linux
            for cmd in ['gedit', 'kate', 'mousepad', 'leafpad']:
                try:
                    subprocess.Popen([cmd])
                    return
                except FileNotFoundError:
                    continue
            raise Exception("No text editor found")

    def _open_browser(self):
        """Open web browser"""
        if self.platform == 'Windows':
            for cmd in [['start', 'chrome'], ['start', 'firefox'], ['start', 'msedge']]:
                try:
                    subprocess.Popen(cmd, shell=True)
                    return
                except:
                    continue
        elif self.platform == 'Darwin':  # macOS
            for app in ['Google Chrome', 'Firefox', 'Safari']:
                try:
                    subprocess.Popen(['open', '-a', app])
                    return
                except:
                    continue
        else:  # Linux
            for cmd in ['firefox', 'google-chrome', 'chromium-browser', 'chromium']:
                try:
                    subprocess.Popen([cmd])
                    return
                except FileNotFoundError:
                    continue
        raise Exception("No web browser found")

    def _open_files(self):
        """Open file manager"""
        if self.platform == 'Windows':
            subprocess.Popen(['explorer.exe'])
        elif self.platform == 'Darwin':  # macOS
            subprocess.Popen(['open', '.'])
        else:  # Linux
            for cmd in ['nautilus', 'dolphin', 'thunar', 'nemo', 'caja']:
                try:
                    subprocess.Popen([cmd])
                    return
                except FileNotFoundError:
                    continue
            raise Exception("No file manager found")

    def listen(self):
        """Main listening loop"""
        if not self.initialize_audio():
            return

        print("\n🎧 Listening for sound beacons...")
        print("Press Ctrl+C to stop\n")

        try:
            while True:
                # Read audio data
                data = self.stream.read(CHUNK_SIZE, exception_on_overflow=False)
                audio_data = np.frombuffer(data, dtype=np.float32)

                # Detect frequency
                bit = self.detect_frequency(audio_data)

                if bit is not None:
                    self.bit_buffer.append(bit)

                    # Check for start marker
                    if self.find_pattern(START_MARKER):
                        print("🎯 Start marker detected!")

                        # Try to extract command
                        command = self.extract_command()
                        if command:
                            self.execute_command(command)
                            # Clear buffer after successful command
                            self.bit_buffer.clear()

        except KeyboardInterrupt:
            print("\n\n👋 Stopping receiver...")

        finally:
            self.cleanup()

    def cleanup(self):
        """Clean up audio resources"""
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        if self.audio:
            self.audio.terminate()
        print("✅ Audio resources cleaned up")

def main():
    """Main entry point"""
    print("=" * 50)
    print("  SOUND BEACON RECEIVER v1.0")
    print("  Ultrasonic Audio Command System")
    print("=" * 50)
    print()

    # Check Python version
    if sys.version_info < (3, 6):
        print("❌ Error: Python 3.6 or higher required")
        sys.exit(1)

    # Check if PyAudio is available
    try:
        import pyaudio
    except ImportError:
        print("❌ Error: PyAudio not installed")
        print("\nPlease install required dependencies:")
        print("  pip install -r requirements.txt")
        print("\nOn Linux, you may also need:")
        print("  sudo apt-get install portaudio19-dev python3-pyaudio")
        sys.exit(1)

    # Create and start receiver
    receiver = SoundBeaconReceiver()
    receiver.listen()

if __name__ == '__main__':
    main()
