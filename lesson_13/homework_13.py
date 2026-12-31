"""
Ваша команда та ви розробляєте систему входу для веб-додатка,
і вам потрібно реалізувати тести на функцію для логування подій в системі входу.
Дано функцію, напишіть набір тестів для неї.
"""

import logging
import unittest

def log_event(username: str, status: str):
    """
    Логує подію входу в систему.

    username: Ім'я користувача, яке входить в систему.

    status: Статус події входу:

    * success - успішний, логується на рівні інфо
    * expired - пароль застаріває і його слід замінити, логується на рівні warning
    * failed  - пароль невірний, логується на рівні error
    """
    log_message = f"Login event - Username: {username}, Status: {status}"

    # Створення та налаштування логера
    logging.basicConfig(
        filename='login_system.log',
        level=logging.INFO,
        format='%(asctime)s - %(message)s'
        )
    logger = logging.getLogger("log_event")

    # Логування події
    if status == "success":
        logger.info(log_message)
    elif status == "expired":
        logger.warning(log_message)
    else:
        logger.error(log_message)

class TestLogEvent(unittest.TestCase):

    def test_success(self):
        with self.assertLogs("log_event", level="INFO") as log:
            log_event("Tom", "success")

        self.assertIn("Status: success", log.output[0])
        self.assertIn("INFO", log.output[0])

    def test_expired(self):
        with self.assertLogs("log_event", level="WARNING") as log:
            log_event("Sara", "expired")

        self.assertIn("Status: expired", log.output[0])
        self.assertIn("WARNING", log.output[0])

    def test_failed(self):
        with self.assertLogs("log_event", level="ERROR") as log:
            log_event("Peter", "failed")

        self.assertIn("Status: failed", log.output[0])
        self.assertIn("ERROR", log.output[0])

if __name__ == "__main__":
    unittest.main()