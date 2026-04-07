import sys
import platform
import os

print(f"Python Version: {sys.version}")
print(f"Python Executable: {sys.executable}")
print(f"Operating System: {platform.system()} {platform.release()} ({platform.machine()})")
print(f"Current Working Directory: {os.getcwd()}")

try:
    import tensorflow as tf
    print(f"TensorFlow Version: {tf.__version__}")
    if hasattr(tf, 'keras'):
        print("tf.keras is available.")
    else:
        print("tf.keras is NOT available directly from tensorflow.")
except ImportError:
    print("TensorFlow is not installed or cannot be imported.")

try:
    import tensorflow.keras as keras
    print("tensorflow.keras is importable as keras.")
except ImportError:
    print("tensorflow.keras is NOT importable as keras.")

try:
    import keras
    print(f"Standalone Keras Version: {keras.__version__}")
except ImportError:
    print("Standalone Keras is not installed or cannot be imported.")
