from enum import Enum
from pathlib import Path

class ResourcePath(Enum):
    RESOURCE_DIR = Path('resources')
    MESSAGES_DIR = Path('messages')
    PROMPTS_DIR = Path('prompts')
    IMAGES_DIR = Path('images')

class ResourceFileName(Enum):
    MAIN_MESSAGE = Path('main.txt')
    RANDOM_FACT = Path('random.txt')