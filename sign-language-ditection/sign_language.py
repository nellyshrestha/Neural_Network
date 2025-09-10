import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import time
import random
try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False
    print("pyttsx3 not available. Text-to-speech disabled.")

class SimpleSignLanguageDetector:
    def __init__(self):
        """Initialize the simple detector with keyboard simulation"""
        self.current_gesture = ""
        self.sentence = ""
        self.running = False
        
        # Initialize TTS if available
        if TTS_AVAILABLE:
            try:
                self.tts = pyttsx3.init()
                self.tts.setProperty('rate', 150)
                self.tts.setProperty('volume', 0.9)
            except:
                self.tts = None
        else:
            self.tts = None
        
        # Sign language alphabet
        self.sign_labels = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
                           'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
                           'U', 'V', 'W', 'X', 'Y', 'Z']
        
        # Character moods
        self.character_mood = "neutral"
    
    def simulate_gesture_detection(self):
        """Simulate gesture detection for demo purposes"""
        while self.running:
            # Simulate random gesture detection
            if random.random() < 0.3:  # 30% chance of detecting a gesture
                gesture = random.choice(self.sign_labels)
                self.current_gesture = gesture
                
                # Update character mood
                self.update_character_mood(gesture)
                
                return gesture
            
            time.sleep(0.5)  # Check every 500ms
        return None
    
    def update_character_mood(self, gesture):
        """Update character mood based on gesture"""
        mood_mapping = {
            'A': 'happy', 'B': 'excited', 'C': 'curious',
            'D': 'determined', 'E': 'energetic', 'F': 'friendly',
            'G': 'gentle', 'H': 'happy', 'I': 'interested',
            'J': 'joyful', 'K': 'kind', 'L': 'loving',
            'M': 'mysterious', 'N': 'neutral', 'O': 'optimistic',
            'P': 'playful', 'Q': 'questioning', 'R': 'relaxed',
            'S': 'sleepy', 'T': 'thoughtful', 'U': 'understanding',
            'V': 'victorious', 'W': 'wondering', 'X': 'excited',
            'Y': 'youthful', 'Z': 'zen'
        }
        
        self.character_mood = mood_mapping.get(gesture, 'neutral')
    
    def speak_text(self, text):
        """Convert text to speech if available"""
        if self.tts and text.strip():
            try:
                self.tts.say(text)
                self.tts.runAndWait()
            except:
                print(f"Would speak: {text}")

class AnimeCharacter:
    def __init__(self, canvas, width=200, height=300):
        self.canvas = canvas
        self.width = width
        self.height = height
        self.mood = "neutral"
        self.colors = {
            'skin': '#FFDBAC',
            'hair': '#4A4A4A',
            'eyes': '#0066CC',
            'mouth': '#FF6B6B',
            'clothing': '#6B73FF'
        }
        
    def draw_character(self, mood="neutral"):
        """Draw anime character with different expressions"""
        self.canvas.delete("character")
        
        # Head
        head_x, head_y = self.width//2, 80
        head_radius = 50
        self.canvas.create_oval(
            head_x-head_radius, head_y-head_radius,
            head_x+head_radius, head_y+head_radius,
            fill=self.colors['skin'], outline="#000", width=2,
            tags="character"
        )
        
        # Hair
        self.canvas.create_arc(
            head_x-head_radius-5, head_y-head_radius-5,
            head_x+head_radius+5, head_y+10,
            start=0, extent=180, fill=self.colors['hair'],
            outline="#000", width=2, tags="character"
        )
        
        # Eyes based on mood
        eye_y = head_y - 10
        left_eye_x, right_eye_x = head_x - 20, head_x + 20
        
        if mood in ["happy", "excited", "joyful", "playful"]:
            # Happy eyes (crescents)
            self.canvas.create_arc(
                left_eye_x-8, eye_y-8, left_eye_x+8, eye_y+8,
                start=0, extent=180, fill=self.colors['eyes'],
                tags="character"
            )
            self.canvas.create_arc(
                right_eye_x-8, eye_y-8, right_eye_x+8, eye_y+8,
                start=0, extent=180, fill=self.colors['eyes'],
                tags="character"
            )
        elif mood in ["sleepy", "zen", "relaxed"]:
            # Sleepy eyes (lines)
            self.canvas.create_line(
                left_eye_x-8, eye_y, left_eye_x+8, eye_y,
                fill="#000", width=3, tags="character"
            )
            self.canvas.create_line(
                right_eye_x-8, eye_y, right_eye_x+8, eye_y,
                fill="#000", width=3, tags="character"
            )
        else:
            # Normal eyes
            self.canvas.create_oval(
                left_eye_x-8, eye_y-8, left_eye_x+8, eye_y+8,
                fill=self.colors['eyes'], outline="#000", width=2,
                tags="character"
            )
            self.canvas.create_oval(
                right_eye_x-8, eye_y-8, right_eye_x+8, eye_y+8,
                fill=self.colors['eyes'], outline="#000", width=2,
                tags="character"
            )
            
            # Pupils
            self.canvas.create_oval(
                left_eye_x-3, eye_y-3, left_eye_x+3, eye_y+3,
                fill="#000", tags="character"
            )
            self.canvas.create_oval(
                right_eye_x-3, eye_y-3, right_eye_x+3, eye_y+3,
                fill="#000", tags="character"
            )
        
        # Mouth based on mood
        mouth_y = head_y + 20
        if mood in ["happy", "excited", "joyful", "playful"]:
            # Smile
            self.canvas.create_arc(
                head_x-15, mouth_y-10, head_x+15, mouth_y+10,
                start=0, extent=-180, outline=self.colors['mouth'],
                width=3, tags="character"
            )
        elif mood in ["sleepy", "relaxed", "zen"]:
            # Small line
            self.canvas.create_line(
                head_x-8, mouth_y, head_x+8, mouth_y,
                fill=self.colors['mouth'], width=2, tags="character"
            )
        else:
            # Neutral mouth
            self.canvas.create_oval(
                head_x-5, mouth_y-3, head_x+5, mouth_y+3,
                fill=self.colors['mouth'], outline="#000", width=1,
                tags="character"
            )
        
        # Body
        body_y = head_y + head_radius + 10
        self.canvas.create_rectangle(
            head_x-30, body_y, head_x+30, body_y+80,
            fill=self.colors['clothing'], outline="#000", width=2,
            tags="character"
        )
        
        # Arms
        arm_y = body_y + 20
        self.canvas.create_line(
            head_x-30, arm_y, head_x-60, arm_y+30,
            fill="#000", width=8, tags="character"
        )
        self.canvas.create_line(
            head_x+30, arm_y, head_x+60, arm_y+30,
            fill="#000", width=8, tags="character"
        )
        
        # Hands
        self.canvas.create_oval(
            head_x-70, arm_y+25, head_x-50, arm_y+35,
            fill=self.colors['skin'], outline="#000", width=2,
            tags="character"
        )
        self.canvas.create_oval(
            head_x+50, arm_y+25, head_x+70, arm_y+35,
            fill=self.colors['skin'], outline="#000", width=2,
            tags="character"
        )

class SimpleSignLanguageGUI:
    def __init__(self):
        self.detector = SimpleSignLanguageDetector()
        self.root = tk.Tk()
        self.root.title("Simple Sign Language Detection Demo")
        self.root.geometry("1000x700")
        self.root.configure(bg='#2C3E50')
        
        self.detection_thread = None
        self.setup_gui()
        
    def setup_gui(self):
        """Setup the GUI"""
        # Main frame
        main_frame = tk.Frame(self.root, bg='#2C3E50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left frame for controls and simulation
        left_frame = tk.Frame(main_frame, bg='#34495E', relief=tk.RAISED, bd=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # Title
        title_label = tk.Label(left_frame, text="Sign Language Detection Demo", 
                              bg='#34495E', fg='white', font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        # Simulation area
        sim_frame = tk.Frame(left_frame, bg='#2C3E50', relief=tk.SUNKEN, bd=2)
        sim_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(sim_frame, text="Camera Feed Simulation", bg='#2C3E50', 
                fg='white', font=('Arial', 12, 'bold')).pack(pady=5)
        
        self.camera_canvas = tk.Canvas(sim_frame, width=400, height=300, bg='black')
        self.camera_canvas.pack(pady=10)
        
        # Add manual input for testing
        manual_frame = tk.Frame(left_frame, bg='#34495E')
        manual_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(manual_frame, text="Manual Input (for testing):", 
                bg='#34495E', fg='white', font=('Arial', 10)).pack()
        
        self.manual_entry = tk.Entry(manual_frame, font=('Arial', 12))
        self.manual_entry.pack(fill=tk.X, pady=5)
        self.manual_entry.bind('<Return>', self.add_manual_gesture)
        
        tk.Button(manual_frame, text="Add Gesture", command=self.add_manual_gesture,
                 bg='#9B59B6', fg='white').pack(pady=2)
        
        # Control buttons
        control_frame = tk.Frame(left_frame, bg='#34495E')
        control_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.start_btn = tk.Button(
            control_frame, text="Start Detection", command=self.start_detection,
            bg='#27AE60', fg='white', font=('Arial', 12, 'bold')
        )
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        self.stop_btn = tk.Button(
            control_frame, text="Stop Detection", command=self.stop_detection,
            bg='#E74C3C', fg='white', font=('Arial', 12, 'bold')
        )
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        self.speak_btn = tk.Button(
            control_frame, text="Speak Text", command=self.speak_current_text,
            bg='#3498DB', fg='white', font=('Arial', 12, 'bold')
        )
        self.speak_btn.pack(side=tk.LEFT, padx=5)
        
        self.clear_btn = tk.Button(
            control_frame, text="Clear Text", command=self.clear_text,
            bg='#F39C12', fg='white', font=('Arial', 12, 'bold')
        )
        self.clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Right frame for character and text
        right_frame = tk.Frame(main_frame, bg='#34495E', relief=tk.RAISED, bd=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(5, 0))
        
        # Character frame
        char_frame = tk.Frame(right_frame, bg='#ECF0F1', relief=tk.SUNKEN, bd=2)
        char_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(char_frame, text="Anime Assistant", bg='#ECF0F1', 
                font=('Arial', 14, 'bold')).pack(pady=5)
        
        self.character_canvas = tk.Canvas(char_frame, width=200, height=300, bg='#ECF0F1')
        self.character_canvas.pack(pady=10)
        
        self.character = AnimeCharacter(self.character_canvas)
        self.character.draw_character()
        
        # Status
        status_frame = tk.Frame(right_frame, bg='#34495E')
        status_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(status_frame, text="Current Gesture:", bg='#34495E', 
                fg='white', font=('Arial', 12, 'bold')).pack()
        
        self.gesture_label = tk.Label(status_frame, text="None", bg='#34495E',
                                    fg='#E74C3C', font=('Arial', 18, 'bold'))
        self.gesture_label.pack()
        
        # Text display
        text_frame = tk.Frame(right_frame, bg='#34495E')
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        tk.Label(text_frame, text="Recognized Text:", bg='#34495E', 
                fg='white', font=('Arial', 12, 'bold')).pack()
        
        self.text_display = scrolledtext.ScrolledText(
            text_frame, height=8, width=30, font=('Arial', 12),
            bg='white', fg='black'
        )
        self.text_display.pack(fill=tk.BOTH, expand=True)
        
        # Instructions
        instructions = """
DEMO INSTRUCTIONS:

1. Click 'Start Detection' to begin simulation
2. The system will randomly detect gestures
3. Use manual input to test specific letters
4. Watch the anime character react!
5. Click 'Speak Text' to hear the result

Note: This is a demo version. Install OpenCV 
and MediaPipe for real camera functionality.
        """
        
        self.text_display.insert(tk.END, instructions)
        
    def start_detection(self):
        """Start the detection simulation"""
        if not self.detector.running:
            self.detector.running = True
            self.detection_thread = threading.Thread(target=self.detection_loop, daemon=True)
            self.detection_thread.start()
            self.update_camera_simulation()
            
    def stop_detection(self):
        """Stop the detection simulation"""
        self.detector.running = False
        
    def detection_loop(self):
        """Main detection loop"""
        while self.detector.running:
            gesture = self.detector.simulate_gesture_detection()
            if gesture:
                self.detector.sentence += gesture + " "
                self.root.after(0, self.update_display, gesture)
            time.sleep(1)
            
    def update_display(self, gesture):
        """Update the display with new gesture"""
        self.gesture_label.configure(text=gesture)
        self.character.draw_character(self.detector.character_mood)
        self.text_display.delete(1.0, tk.END)
        self.text_display.insert(1.0, self.detector.sentence)
        
    def update_camera_simulation(self):
        """Update the camera simulation display"""
        if self.detector.running:
            # Clear canvas
            self.camera_canvas.delete("all")
            
            # Draw simulated camera feed
            self.camera_canvas.create_rectangle(0, 0, 400, 300, fill='#1a1a1a', outline='gray')
            self.camera_canvas.create_text(200, 50, text="CAMERA SIMULATION", 
                                         fill='white', font=('Arial', 14, 'bold'))
            
            # Draw hand representation
            if self.detector.current_gesture:
                self.camera_canvas.create_text(200, 150, 
                                             text=f"Detected: {self.detector.current_gesture}", 
                                             fill='lime', font=('Arial', 16, 'bold'))
                
                # Draw simple hand shape
                self.camera_canvas.create_oval(150, 180, 250, 250, fill='#FFDBAC', outline='white', width=2)
                self.camera_canvas.create_text(200, 215, text="✋", fill='white', font=('Arial', 20))
            else:
                self.camera_canvas.create_text(200, 150, text="No gesture detected", 
                                             fill='gray', font=('Arial', 12))
                
            self.root.after(500, self.update_camera_simulation)
            
    def add_manual_gesture(self, event=None):
        """Add gesture manually for testing"""
        gesture = self.manual_entry.get().upper()
        if gesture and gesture in self.detector.sign_labels:
            self.detector.current_gesture = gesture
            self.detector.update_character_mood(gesture)
            self.detector.sentence += gesture + " "
            self.update_display(gesture)
            self.manual_entry.delete(0, tk.END)
        elif gesture:
            messagebox.showwarning("Invalid Input", "Please enter a valid letter (A-Z)")
            
    def speak_current_text(self):
        """Speak the current text"""
        text = self.text_display.get(1.0, tk.END).strip()
        if text:
            threading.Thread(target=self.detector.speak_text, args=(text,), daemon=True).start()
            
    def clear_text(self):
        """Clear all text"""
        self.text_display.delete(1.0, tk.END)
        self.detector.sentence = ""
        self.detector.current_gesture = ""
        self.gesture_label.configure(text="None")
        
    def run(self):
        """Run the application"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
        
    def on_closing(self):
        """Handle closing"""
        self.stop_detection()
        self.root.destroy()

if __name__ == "__main__":
    print("Simple Sign Language Detection Demo")
    print("This demo version works without OpenCV/MediaPipe")
    print("Install the full dependencies for camera functionality")
    
    app = SimpleSignLanguageGUI()
    app.run()