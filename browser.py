from urllib.parse import urlparse
import socket
from typing import Tuple
import io

SUPPORTED_SCHEME = ["http"]
DEFAULT_PORT = 80
DEFAULT_PATH = "/"


class Url:
    def __init__(self, url: str):
        self.url = urlparse(url)

        assert (
            self.url.scheme == "http"
        ), f"Supported scheme: {",".join(SUPPORTED_SCHEME)}"

        self.socket = socket.socket(
            family=socket.AF_INET,
            type=socket.SOCK_STREAM,
            proto=socket.IPPROTO_TCP,
        )

    def request(self):
        port = DEFAULT_PORT if self.url.port is None else self.url.port
        path = self.url.path if self.url.path else DEFAULT_PATH
        self.socket.connect((self.url.hostname, port))

        request = "\r\n".join(
            [
                f"GET {path} HTTP/1.0",
                f"Host: {self.url.hostname}",
                "",
                ""
            ]
        )

        file = self.socket.makefile("rw", encoding="utf8", newline="\r\n")

        file.write(request)
        file.flush()

        headers, body = self.parse_response(file)
        print(headers)
        print(body)
        file.close()
        self.socket.close()

        return body

    def parse_response(self, file: io.TextIOWrapper) -> Tuple[dict, dict]:
        headers = {}
        body = {}

        statusline = file.readline()
        print(statusline)

        line = file.readline()
        while line != "\r\n":
            header, value = line.split(":", 1)
            headers[header.casefold()] = value.strip()
            line = file.readline()

        body = file.read()

        return headers, body



url = Url("http://www.example.com")
url.request()

