from urllib.parse import urljoin, urlparse

import allure
import requests

from common.config_loader import get_base_url, get_timeout


class RequestClient:
    def __init__(self, base_url: str | None = None, timeout: int | None = None):
        self.base_url = (base_url or get_base_url()).rstrip("/") + "/"
        self.timeout = timeout or get_timeout()
        self.session = requests.Session()

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        parsed_path = urlparse(path)
        url = path if parsed_path.scheme and parsed_path.netloc else urljoin(self.base_url, path.lstrip("/"))
        kwargs.setdefault("timeout", self.timeout)

        with allure.step(f"{method.upper()} {url}"):
            response = self.session.request(method=method, url=url, **kwargs)
            allure.attach(
                f"status_code: {response.status_code}\n\n{response.text}",
                name="response",
                attachment_type=allure.attachment_type.TEXT,
            )
            return response

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs) -> requests.Response:
        return self.request("PUT", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.request("DELETE", path, **kwargs)
