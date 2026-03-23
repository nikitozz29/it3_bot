import aiofiles

class Reader:
    def __init__(self, path):
        self._path = path

    async def load(self):
        async with aiofiles.open(self._path, 'r', encoding='UTF-8') as file:
            return await file.read()