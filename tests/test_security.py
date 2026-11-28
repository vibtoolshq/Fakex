"""Security regression for the bounded photo response boundary."""

import httpx
import pytest

from fakex.photos.fetcher import DEFAULT_HEADERS, _check_response


def test_photo_rejects_http_content_decompression():
    assert DEFAULT_HEADERS["Accept-Encoding"] == "identity"
    request = httpx.Request("GET", "https://example.test/photo")
    response = httpx.Response(200, headers={"Content-Encoding": "gzip"}, request=request)
    with pytest.raises(ValueError, match="content encoding"):
        _check_response(response)
    _check_response(httpx.Response(200, headers={"Content-Encoding": "identity"}, request=request))
