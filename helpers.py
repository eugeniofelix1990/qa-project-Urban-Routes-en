import json
import time
from selenium.common import WebDriverException


def retrieve_phone_code(driver) -> str:
    """This code returns a phone confirmation code as a string.
    Use it when the application expects the confirmation code to pass it to your tests.
    The phone confirmation code can only be retrieved after requesting it in the application."""
    code = None
    for _ in range(10):
        try:
            logs = [
                log["message"]
                for log in driver.get_log('performance')
                if log.get("message") and 'api/v1/number?number' in log.get("message")
            ]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd(
                    'Network.getResponseBody',
                    {'requestId': message_data["params"]["requestId"]}
                )
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception(
                "Phone confirmation code was not found.\n"
                "Use 'retrieve_phone_code' only after requesting the code in your application."
            )
        return code
