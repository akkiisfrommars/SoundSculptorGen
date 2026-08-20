import random
import time
import math

# Minimal dependencies, so no requirements.txt needed for this small project.

def generate_sound_element(emotion_intensity, environmental_factor):
    """Generates a single sound element based on emotion and environment."""
    base_frequency = 100 + emotion_intensity * 500
    duration = 0.1 + emotion_intensity * 0.5
    amplitude = 0.1 + emotion_intensity * 0.4
    
    # Environmental factor influences complexity and variation
    frequency_variation = environmental_factor * 50
    duration_variation = environmental_factor * 0.2
    amplitude_variation = environmental_factor * 0.2

    freq = base_frequency + random.uniform(-frequency_variation, frequency_variation)
    dur = duration + random.uniform(-duration_variation, duration_variation)
    amp = amplitude + random.uniform(-amplitude_variation, amplitude_variation)

    # Ensure values are within reasonable bounds
    freq = max(20, min(freq, 2000))
    dur = max(0.05, min(dur, 2.0))
    amp = max(0.01, min(amp, 1.0))

    return {
        "frequency": freq,
        "duration": dur,
        "amplitude": amp
    }

def map_emotion_to_intensity(emotion):
    """Maps a simple emotion string to a numerical intensity (0.0 to 1.0)."""
    emotion_map = {
        "calm": 0.2,
        "peaceful": 0.3,
        "content": 0.4,
        "curious": 0.6,
        "joyful": 0.8,
        "energetic": 0.9,
        "anxious": 0.7,
        "melancholy": 0.5,
        "neutral": 0.1
    }
    return emotion_map.get(emotion.lower(), 0.5) # Default to neutral if not found

def map_environment_to_factor(environment_seed):
    """Maps an environmental seed string to a numerical factor (0.0 to 1.0)."""
    # Simple mapping, could be more complex (e.g., using hash of seed)
    environment_map = {
        "forest": 0.7,
        "ocean": 0.8,
        "city": 0.9,
        "mountains": 0.6,
        "desert": 0.4,
        "rain": 0.85,
        "wind": 0.75,
        "night": 0.3,
        "day": 0.6
    }
    # Use a default if the seed is not in the map, or if it's a custom seed
    # For custom seeds, we can use a simple hash-based approach for some variation
    if environment_seed.lower() in environment_map:
        return environment_map[environment_seed.lower()]
    else:
        # Simple pseudo-randomness based on seed for unknown environments
        hash_val = sum(ord(c) for c in environment_seed.lower()) % 1000
        return (hash_val / 1000.0) * 0.5 + 0.2 # Scale to a reasonable range

def generate_soundscape(emotion_palette, environmental_seed, duration_seconds=10, num_elements=50):
    """Generates and 'plays' a short ambient soundscape."""
    print(f"\n--- Generating Soundscape ---")
    print(f"Emotion Palette: {emotion_palette}")
    print(f"Environmental Seed: {environmental_seed}")
    print(f"Duration: {duration_seconds}s, Elements: {num_elements}")
    print("---------------------------")

    environmental_factor = map_environment_to_factor(environmental_seed)
    
    # Average emotion intensity from the palette
    total_intensity = 0
    for emotion in emotion_palette:
        total_intensity += map_emotion_to_intensity(emotion)
    avg_emotion_intensity = total_intensity / len(emotion_palette) if emotion_palette else 0.5

    soundscape = []
    for _ in range(num_elements):
        # Introduce some randomness in element generation, influenced by overall intensity
        element_emotion_intensity = avg_emotion_intensity + random.uniform(-0.2, 0.2)
        element_emotion_intensity = max(0, min(element_emotion_intensity, 1.0))
        
        sound_element = generate_sound_element(element_emotion_intensity, environmental_factor)
        soundscape.append(sound_element)

    # Simulate playing the soundscape
    start_time = time.time()
    current_time = 0
    element_index = 0
    
    print("\nPlaying soundscape...")
    while current_time < duration_seconds and element_index < len(soundscape):
        element = soundscape[element_index]
        # In a real application, this would involve audio synthesis and playback
        # For this simulation, we just print the parameters and wait
        print(f"  - Freq: {element['frequency']:.2f} Hz, Dur: {element['duration']:.2f}s, Amp: {element['amplitude']:.2f}")
        
        # Simulate playing the element for its duration, but don't exceed total duration
        play_duration = min(element['duration'], duration_seconds - current_time)
        time.sleep(play_duration)
        
        current_time += play_duration
        element_index += 1

    print("\nSoundscape finished.")

if __name__ == "__main__":
    # Example Usage:
    # Define your emotional palette (list of emotions)
    my_emotion_palette = ["calm", "curious", "peaceful"]
    
    # Define your environmental seed (string describing the environment)
    my_environmental_seed = "forest"
    
    # Generate and play the soundscape
    generate_soundscape(my_emotion_palette, my_environmental_seed, duration_seconds=15, num_elements=75)

    print("\n--- Another Example ---")
    my_emotion_palette_2 = ["energetic", "joyful", "curious"]
    my_environmental_seed_2 = "city rain"
    generate_soundscape(my_emotion_palette_2, my_environmental_seed_2, duration_seconds=10, num_elements=50)
