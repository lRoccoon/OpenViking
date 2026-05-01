# Copyright (c) 2026 Beijing Volcano Engine Technology Co., Ltd.
# SPDX-License-Identifier: AGPL-3.0

from openviking.storage.viking_fs import VikingFS


def _decode(data: bytes) -> str:
    fs = VikingFS.__new__(VikingFS)
    return fs._decode_bytes(data)


def test_decode_bytes_preserves_mostly_utf8_text_with_invalid_bytes():
    """A small corrupt byte must not make the whole UTF-8 document latin-1 mojibake."""
    data = "本目录包含中文概览\n".encode("utf-8") + b"\xff" + "继续阅读".encode("utf-8")

    decoded = _decode(data)

    assert "本目录包含中文概览" in decoded
    assert "继续阅读" in decoded
    assert "�" in decoded
    assert "æ" not in decoded


def test_decode_bytes_still_supports_gbk_text():
    data = "本目录包含 GBK 中文".encode("gbk")

    assert _decode(data) == "本目录包含 GBK 中文"


def test_decode_bytes_still_uses_latin1_for_non_utf8_western_text():
    assert _decode(b"caf\xe9") == "café"
