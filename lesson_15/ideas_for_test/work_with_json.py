
import os
import json
import logging

# Налаштування логера
logging.basicConfig(
    filename='json__error.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

folder = 'work_with_json'

# Перевірка всіх JSON-файлів
for filename in os.listdir(folder):

    if filename.endswith('.json'):

        file_path = os.path.join(folder, filename)

        try:
            with open(file_path, 'r') as json_file:
                json.load(json_file)

            print(filename, '- JSON валідний')

        except json.JSONDecodeError as error:
            logger.error(
                'Файл %s невалідний: %s',
                filename,
                error
            )

            print(filename, '- JSON невалідний')

print('Перевірку завершено!')