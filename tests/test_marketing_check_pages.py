"""Tests for plugins/marketing-skills/scripts/check_pages.py.

Stdlib only and no internet: DNS is faked, and every connection goes to a server on this machine.
The fakes replace only `lookup` (DNS) and `dial` (TCP connect), so the address checks between them are real.
"""

import contextlib
import gzip
import importlib.util
import io
import json
import os
import shutil
import signal
import socket
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import tracemalloc
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from random import Random
from unittest import mock

sys.dont_write_bytecode = True  # keep __pycache__ out of the plugin folder
SCRIPT = Path(__file__).resolve().parent.parent / "plugins" / "marketing-skills" / "scripts" / "check_pages.py"

spec = importlib.util.spec_from_file_location("check_pages", SCRIPT)
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)

REAL_DIAL = cp.dial
REAL_TLS_CONTEXT = cp.tls_context
IGNORE_EOF = getattr(ssl, "OP_IGNORE_UNEXPECTED_EOF", 0)  # 0 where the TLS library has no such option
REAL_SOURCE_ADDRESS = getattr(cp, "source_address", None)
PUBLIC = "93.184.216.34"
OTHER_PUBLIC = "93.184.216.35"
SITEMAP_NS = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'


def address(ip, port=80):
    if ":" in ip:
        return (socket.AF_INET6, socket.SOCK_STREAM, 6, "", (ip, port, 0, 0))
    return (socket.AF_INET, socket.SOCK_STREAM, 6, "", (ip, port))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        host = self.headers.get("Host", "")
        self.server.seen.append((host, self.path, dict(self.headers)))
        answer = self.server.routes.get((host, self.path), (404, {}, b""))
        if callable(answer):
            return answer(self)
        status, headers, body = answer
        self.send_response(status)
        for name, value in headers.items():
            for item in value if isinstance(value, list) else [value]:
                self.send_header(name, item)
        if not any(name.lower() == "content-length" for name in headers):
            self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        with contextlib.suppress(OSError):
            self.wfile.write(body)

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address):
        pass  # the checker hanging up early is expected in these tests


class NetworkCase(unittest.TestCase):
    def setUp(self):
        self.server = Server(("127.0.0.1", 0), Handler)
        self.server.routes, self.server.seen = {}, []
        threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.hosts = {"site.test": [PUBLIC], "www.site.test": [PUBLIC], "other.test": [OTHER_PUBLIC]}
        self.lookups, self.dialed = [], []
        fakes = (("lookup", self.lookup), ("dial", self.dial), ("source_address", lambda family, sockaddr: None))
        for name, fake in fakes:
            patcher = mock.patch.object(cp, name, fake, create=True)
            patcher.start()
            self.addCleanup(patcher.stop)

    def lookup(self, host, port):
        self.lookups.append(host)
        if host not in self.hosts:
            raise socket.gaierror("unknown host")
        return [address(ip, port) for ip in self.hosts[host]]

    def dial(self, family, sockaddr, timeout):
        self.dialed.append(sockaddr[0])
        return socket.create_connection(self.server.server_address, timeout=timeout)

    def route(self, path, body=b"", status=200, host="site.test", **headers):
        body = body.encode() if isinstance(body, str) else body
        headers = {name.replace("_", "-"): value for name, value in headers.items()}
        self.server.routes[(host, path)] = (status, headers, body)

    def page(self, html, path="/", **headers):
        headers.setdefault("Content_Type", "text/html; charset=utf-8")
        self.route(path, html, **headers)

    def redirect(self, path, location, status=301, host="site.test", **headers):
        self.route(path, status=status, host=host, Location=location, **headers)

    def check(self, *urls):
        report = cp.check(list(urls) or ["http://site.test/"])
        json.dumps(report)  # always serializable
        return report["pages"]

    def requested(self, path=None):
        return [p for _, p, _ in self.server.seen if path in (None, p)]


class Addresses(NetworkCase):
    def test_internal_and_special_addresses_are_not_public(self):
        for ip in (
            "0.0.0.0", "10.0.0.1", "100.64.0.1", "100.100.100.200", "127.0.0.1", "127.255.255.254",
            "168.63.129.16", "169.254.169.254", "172.16.0.1", "172.31.255.255", "192.0.0.192", "192.0.2.1",
            "192.88.99.1", "192.168.1.1", "198.18.0.1", "198.51.100.1", "203.0.113.1", "224.0.0.1", "240.0.0.1",
            "255.255.255.255", "::", "::1", "::127.0.0.1", "::ffff:127.0.0.1", "::ffff:93.184.216.34",
            "64:ff9b::7f00:1", "64:ff9b:1::1", "100::1", "2001::1", "2001:db8::1", "2002:7f00:1::", "3fff::1",
            "5f00::1", "fc00::1", "fd00:ec2::254", "fd20:ce::254", "fe80::1", "fe80::1%en0", "fec0::1", "ff02::1",
            "not-an-ip",
        ):
            with self.subTest(ip=ip):
                self.assertFalse(cp.is_public(ip))

    def test_ordinary_addresses_are_public(self):
        for ip in (PUBLIC, "1.1.1.1", "172.32.0.1", "2606:4700:4700::1111", "2a00:1450:4001:800::200e"):
            with self.subTest(ip=ip):
                self.assertTrue(cp.is_public(ip))

    def test_every_spelling_of_an_internal_host_is_refused(self):
        self.hosts.update({"localhost": ["127.0.0.1"], "127.0.0.1": ["127.0.0.1"], "::1": ["::1"],
                           "::ffff:a9fe:a9fe": ["::ffff:169.254.169.254"],  # the spelling depends on the Python version
                           "::ffff:169.254.169.254": ["::ffff:169.254.169.254"], "169.254.169.254": ["169.254.169.254"]})
        dot, full = chr(0x3002), "".join(chr(0xFF10 + n) for n in (1, 2, 7))
        for host, reason in (
            ("127.0.0.1", "blocked_address"), ("localhost", "blocked_address"), ("LOCALHOST.", "blocked_address"),
            ("localhost" + dot, "blocked_address"), ("[::1]", "blocked_address"), ("[0:0::0:1]", "blocked_address"),
            ("[::ffff:169.254.169.254]", "blocked_address"), ("169.254.169.254", "blocked_address"),
            (full + ".0.0.1", "blocked_address"), (f"127{dot}0{dot}0{dot}1", "blocked_address"),
            ("2130706433", "invalid_url"), ("0x7f000001", "invalid_url"), ("127.1", "invalid_url"),
            ("0177.0.0.1", "invalid_url"), ("site.0x1", "invalid_url"), ("[fe80::1%en0]", "invalid_url"),
            ("[2606:4700::1%" + chr(0xE9) + "]", "invalid_url"),
        ):
            with self.subTest(host=ascii(host)):
                page = self.check(f"http://{host}/")[0]
                self.assertEqual((page["outcome"], page["reason"]), ("not_checked", reason))
        self.assertEqual(self.dialed, [])

    def test_this_computer_and_its_ipv6_network_are_refused(self):
        own, lan = "2a00:1450:4001:800::200e", "2a00:1450:4001:8ab::99"
        for target, source, refused in (
            (own, own, True), (lan, own, True), (PUBLIC, PUBLIC, True),
            ("2606:4700:4700::1111", own, False), (PUBLIC, "192.168.0.7", False), (PUBLIC, None, False),
            (own, "fe80::1%en0", False),
        ):
            with self.subTest(target=target, source=source):
                self.assertEqual(cp.is_own_network(target, source), refused)
        self.hosts["site.test"] = [PUBLIC, own]
        with mock.patch.object(cp, "source_address", lambda family, sockaddr: own):
            self.assertEqual(self.check()[0]["reason"], "blocked_address")
        self.assertEqual(self.dialed, [])

    def test_own_network_is_checked_again_after_connecting_and_before_sending(self):
        own = "2a00:1450:4001:800::200e"
        self.hosts["site.test"] = [own]
        sock = mock.Mock()
        sock.getsockname.return_value = ("2a00:1450:4001:8ab::99", 1, 0, 0)
        with mock.patch.object(cp, "dial", lambda *_: sock):
            self.assertEqual(self.check()[0]["reason"], "blocked_address")
        sock.sendall.assert_not_called()
        sock.close.assert_called()

    def test_source_address_is_this_computer_for_its_own_addresses(self):
        self.assertEqual(REAL_SOURCE_ADDRESS(socket.AF_INET, ("127.0.0.1", 80)), "127.0.0.1")

    def test_tries_at_most_a_few_addresses(self):
        self.hosts["site.test"] = [f"93.184.216.{n}" for n in range(1, 10)]
        tried = []

        def refuse(family, sockaddr, timeout):
            tried.append(sockaddr[0])
            raise ConnectionRefusedError

        with mock.patch.object(cp, "dial", refuse):
            self.assertEqual(self.check()[0]["reason"], "connection_error")
        self.assertEqual(len(tried), cp.MAX_ADDRESSES)

    def test_real_dial_connects_to_the_given_address_with_a_timeout(self):
        sock = REAL_DIAL(socket.AF_INET, self.server.server_address, 1.5)
        self.addCleanup(sock.close)
        self.assertEqual((sock.getpeername(), sock.gettimeout()), (self.server.server_address, 1.5))

    def test_one_internal_address_among_public_ones_is_enough_to_refuse(self):
        for ips in ([PUBLIC, "169.254.169.254"], ["10.0.0.1", PUBLIC], [PUBLIC, "::1"]):
            with self.subTest(ips=ips):
                self.hosts["site.test"] = ips
                self.assertEqual(self.check()[0]["reason"], "blocked_address")
        self.assertEqual(self.dialed, [])

    def test_connects_to_the_address_it_checked(self):
        self.page("<p>ok")
        answers = iter([[PUBLIC], [OTHER_PUBLIC], [PUBLIC]])
        with mock.patch.object(cp, "lookup", lambda host, port: [address(ip) for ip in next(answers)]):
            self.check()
        self.assertEqual(self.dialed, [PUBLIC, OTHER_PUBLIC, PUBLIC])

    def test_dns_rebinding_between_requests_is_refused(self):
        self.page("<p>ok")
        answers = iter([[PUBLIC]] + [["127.0.0.1"]] * 9)
        with mock.patch.object(cp, "lookup", lambda host, port: [address(ip) for ip in next(answers)]):
            page = self.check()[0]
        self.assertEqual(page["reason"], "blocked_address")
        self.assertEqual(self.dialed, [PUBLIC])

    def test_tries_the_next_checked_address_when_one_fails(self):
        self.page("<p>ok")
        self.hosts["site.test"] = [OTHER_PUBLIC, PUBLIC]
        dial = self.dial

        def flaky(family, sockaddr, timeout):
            if sockaddr[0] == OTHER_PUBLIC:
                raise ConnectionRefusedError
            return dial(family, sockaddr, timeout)

        with mock.patch.object(cp, "dial", flaky):
            self.assertEqual(self.check()[0]["status"], 200)


class Urls(NetworkCase):
    BAD = (
        ("file:///etc/passwd", "unsupported_scheme"),
        ("ftp://site.test/", "unsupported_scheme"),
        ("gopher://site.test/", "unsupported_scheme"),
        ("site.test", "unsupported_scheme"),
        ("http://", "invalid_url"),
        ("http://user:pass@site.test/", "credentials_in_url"),
        ("http://@site.test/", "credentials_in_url"),
        ("http://site.test\\@other.test/", "credentials_in_url"),
        ("http://site.test:8080/", "blocked_port"),
        ("http://site.test:22/", "blocked_port"),
        ("http://site.test:99999/", "invalid_url"),
        ("http://site.test:0/", "blocked_port"),
        ("http://[::1/", "invalid_url"),
        ("http://si te.test/", "invalid_url"),
        ("http://site.test/\r\nX-Injected: 1", "invalid_url"),
        ("http://site.test/\x00", "invalid_url"),
        ("http://a..b/", "invalid_url"),
        ("http://site_%41.test/", "invalid_url"),
        ("http://site.test/" + "a" * 3000, "invalid_url"),
        ("http://site.test/" + chr(0xE9) * 700, "invalid_url"),  # too long once encoded
        ("http://" + "a" * 64 + ".test/", "invalid_url"),
        ("http://" + "a." * 130 + "test/", "invalid_url"),
        ("http://fa" + chr(0xDF) + ".test/", "invalid_url"),  # IDNA 2003 would pick another domain
        ("http://a" + chr(0x200D) + "b.test/", "invalid_url"),
        ("--worker", "unsupported_scheme"),
    )

    def test_bad_urls_are_refused_before_dns(self):
        for url, reason in self.BAD:
            with self.subTest(url=url):
                page = self.check(url)[0]
                self.assertEqual((page["outcome"], page["reason"]), ("not_checked", reason))
        self.assertEqual(self.lookups, [])

    def test_non_ascii_paths_are_encoded(self):
        self.page("<p>ok", path="/caf%C3%A9?q=%C3%A7")
        self.assertEqual(self.check("http://site.test/café?q=ç")[0]["status"], 200)

    def test_long_unicode_labels_are_refused_quickly(self):
        started = time.monotonic()
        for dot in ".", chr(0x3002), chr(0xFF0E), chr(0xFF61):
            for length in [1900] + [63] * 100:
                self.assertIsNone(cp.normalize("http://" + chr(0xFDFA) * length + dot + "test/"))
        self.assertLess(time.monotonic() - started, 0.5)

    def test_dot_segments_are_removed_before_every_check(self):
        for path, expected in (
            ("/a/./b", "/a/b"), ("/a/../b", "/b"), ("/../../b", "/b"), ("/a/%2e%2E/b", "/b"), ("/a/..", "/"),
            ("/a/.", "/a/"), ("/a//../b", "/a/b"), ("/a?x=/../y", "/a?x=/../y"), ("/a/...", "/a/..."),
        ):
            with self.subTest(path=path):
                self.assertEqual(cp.parse_url("http://site.test" + path).path, expected)

    def test_parsing_a_parsed_url_changes_nothing(self):
        random = Random(1)
        pieces = ["%", "%%", "2", "e", "E", "5", "32", "/", "..", ".", "%2e", "%25", "%2", "?", "a", chr(0xE9), "*", "$"]
        for _ in range(3000):
            url = "http://site.test/" + "".join(random.choice(pieces) for _ in range(random.randrange(1, 12)))
            once = cp.parse_url(url).url
            self.assertEqual(cp.parse_url(once).url, once, url)

    def test_dot_segments_cannot_bypass_robots_txt(self):
        self.route("/robots.txt", "User-agent: *\nDisallow: /private")
        self.redirect("/hop", "http://site.test/public/%2e%2e/private/x")
        self.redirect("/double", "http://site.test/public/%252e%252e/../../private/x")
        self.redirect("/mixed", "http://site.test/x/%2E./private/x")
        self.assertEqual(cp.parse_url("http://site.test/public/%%32e%%32e/private/x").path,
                         "/public/%252e%252e/private/x")
        for path in ("/public/../private/x", "/./private", "/hop", "/double", "/mixed"):
            with self.subTest(path=path):
                self.assertEqual(self.check("http://site.test" + path)[0]["reason"],
                                 "robots_txt_disallows_this_tool")

    def test_unknown_host_is_a_dns_error(self):
        self.assertEqual(self.check("http://missing.test/")[0]["reason"], "dns_error")


class Redirects(NetworkCase):
    def test_reports_the_chain(self):
        self.redirect("/", "/a", 302)
        self.redirect("/a", "http://other.test/b")
        self.route("/b", "<p>ok", host="other.test", Content_Type="text/html")
        page = self.check()[0]
        self.assertEqual((page["outcome"], page["status"], page["checks"]["redirects"]), ("checked", 200, 2))
        chain = page["untrusted_page_data"]["requests"]
        self.assertEqual([hop["status"] for hop in chain], [302, 301, 200])
        self.assertEqual(chain[-1]["url"], "http://other.test/b")

    def test_redirects_to_forbidden_places_are_refused(self):
        self.hosts["inside.test"] = ["10.0.0.5"]
        for location, reason in (
            ("http://127.0.0.1/admin", "blocked_address"),
            ("http://169.254.169.254/latest/meta-data/", "blocked_address"),
            ("//inside.test/", "blocked_address"),
            ("http://[::1]/", "blocked_address"),
            ("file:///etc/passwd", "unsupported_scheme"),
            ("http://user:pass@other.test/", "credentials_in_url"),
            ("http://other.test:6379/", "blocked_port"),
            ("http://[bad/", "invalid_url"),
            ("http://[2606:4700::1%" + chr(0xE9) + "]/", "invalid_url"),
            ("http:\\\\other.test\\x", "invalid_url"),  # browsers would leave the site
            ("///other.test/x", "invalid_url"),
            ("/\\other.test/x", "invalid_url"),
            ("http:/other.test/x", "invalid_url"),
            ("/\t//other.test/x", "invalid_url"),
        ):
            with self.subTest(location=location):
                self.dialed.clear()
                self.redirect("/", location)
                # IP literals must reach the real address check, so resolve them as themselves.
                fake = lambda host, port: [address(host, port)] if cp.is_ip(host) else self.lookup(host, port)
                with mock.patch.object(cp, "lookup", fake):
                    page = self.check()[0]
                self.assertEqual((page["outcome"], page["reason"]), ("not_checked", reason))
                self.assertEqual(page["untrusted_page_data"]["requests"][0]["status"], 301)
                self.assertEqual(set(self.dialed), {PUBLIC})

    def test_backslash_in_a_redirect_query_is_allowed(self):
        self.redirect("/", "/go?next=C:\\temp")
        self.page("<p>ok", path="/go?next=C:%5Ctemp")
        self.assertEqual(self.check()[0]["status"], 200)

    def test_redirect_loops_stop_after_five_redirects(self):
        self.redirect("/", "/")
        page = self.check()[0]
        self.assertEqual(page["reason"], "too_many_redirects")
        self.assertEqual(len(self.requested("/")), 6)

    def test_sends_no_cookies_credentials_or_referer_and_identifies_itself(self):
        self.redirect("/", "/next", Set_Cookie="session=1")
        self.page("<p>ok", path="/next")
        with mock.patch.dict(os.environ, {"http_proxy": "http://127.0.0.1:1", "HTTP_PROXY": "http://127.0.0.1:1"}):
            self.assertEqual(self.check()[0]["status"], 200)
        for _, path, headers in self.server.seen:
            with self.subTest(path=path):
                self.assertEqual(set(headers), {"Host", "User-Agent", "Accept", "Accept-Encoding", "Connection"})
                self.assertIn(cp.TOOL, headers["User-Agent"])


class Limits(NetworkCase):
    def assert_incomplete(self, page, problem):
        self.assertEqual(page["body_problem"], problem)
        self.assertEqual(page["checks"]["json_ld"], "incomplete")
        self.assertEqual(page["checks"]["canonical"], "incomplete")
        self.assertEqual(page["checks"]["noindex"], "incomplete")

    def test_large_download_is_cut_and_never_reported_as_absent(self):
        self.page(b"x" * (cp.MAX_DOWNLOAD + 1))
        self.assert_incomplete(self.check()[0], "size_limit")

    def test_endless_download_is_cut(self):
        sent = []

        def endless(handler):
            handler.send_response(200)
            handler.send_header("Content-Type", "text/html")
            handler.end_headers()
            with contextlib.suppress(OSError):
                while len(sent) < 1000:
                    handler.wfile.write(b"x" * 65536)
                    sent.append(1)

        self.server.routes[("site.test", "/")] = endless
        self.assert_incomplete(self.check()[0], "size_limit")
        self.assertLess(len(sent), 1000)

    def test_framing_bytes_count_toward_the_download_cap(self):
        sent = []

        def flood(handler, piece):
            with contextlib.suppress(OSError):
                handler.wfile.write(b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n" if piece[:1] == b"1" else b"")
                for _ in range(2000):
                    handler.wfile.write(piece)
                    sent.append(len(piece))

        for piece in (b"1;" + b"x" * 60000 + b"\r\nx\r\n", b"HTTP/1.1 100 Continue\r\n\r\n" * 2500):
            with self.subTest(piece=piece[:12]):
                sent.clear()
                self.server.routes[("site.test", "/")] = lambda handler, piece=piece: flood(handler, piece)
                page = self.check()[0]
                # Python 3.15 itself refuses more than 100 interim responses, before our limit is reached.
                reasons = ("size_limit",) if piece[:2] == b"1;" else ("size_limit", "invalid_response")
                self.assertEqual(page["outcome"], "not_checked")
                self.assertIn(page["reason"], reasons)
                self.assertLess(sum(sent), 40 * 1024 * 1024)

    def test_gzip_bomb_is_cut(self):
        bomb = gzip.compress(b"\0" * (60 * 1024 * 1024))
        self.assertLess(len(bomb), cp.MAX_DOWNLOAD)
        self.page(bomb, Content_Encoding="gzip")
        self.assert_incomplete(self.check()[0], "size_limit")

    def test_inflate_never_returns_more_than_the_limit(self):
        data, problem = cp.inflate(gzip.compress(b"\0" * 1_000_000), 1000)
        self.assertEqual((len(data), problem), (1000, "size_limit"))

    def test_inflate_does_not_expand_a_bomb_in_memory(self):
        bomb = gzip.compress(b"\0" * (60 * 1024 * 1024))
        tracemalloc.start()
        self.addCleanup(tracemalloc.stop)
        cp.inflate(bomb, 1000)
        self.assertLess(tracemalloc.get_traced_memory()[1], 5 * 1024 * 1024)

    def test_many_small_gzip_members_are_not_followed(self):
        started = time.monotonic()
        _, problem = cp.inflate(gzip.compress(b"") * 200_000, 1000)
        self.assertEqual(problem, "bad_gzip")
        self.assertLess(time.monotonic() - started, 1)

    def test_valid_gzip_is_read(self):
        self.page(gzip.compress(b'<link rel="canonical" href="http://site.test/">'), Content_Encoding="gzip")
        self.assertEqual(self.check()[0]["checks"]["canonical"], "self")

    def test_broken_or_unsupported_bodies_are_incomplete(self):
        for problem, body, headers in (
            ("bad_gzip", b"not gzip", {"Content_Encoding": "gzip"}),
            ("bad_gzip", gzip.compress(b"<p>" * 99)[:-12], {"Content_Encoding": "gzip"}),
            ("unsupported_encoding", b"x", {"Content_Encoding": "br"}),
            ("unsupported_encoding", gzip.compress(b"<p>"), {}),
            ("unsupported_encoding", b"x", {"Transfer_Encoding": "gzip"}),
            ("unsupported_charset", "<p>x".encode("utf-16-le"), {"Content_Type": "text/html; charset=utf-7"}),
            ("unsupported_charset", b"<p>plain", {"Content_Type": "text/html; charset=punycode"}),
            ("unsupported_charset", "<p>x".encode("utf-16-le"), {}),
            ("unsupported_charset", b"<meta charset='x-unknown'>", {"Content_Type": "text/html"}),
            ("partial_response", b"<p>x", {"status": 206}),
            ("truncated", b"<p>short", {"Content_Length": "5000"}),
            ("truncated", b"400\r\n<p>short", {"Transfer_Encoding": "chunked", "Content_Length": "0"}),
        ):
            with self.subTest(problem=problem, headers=headers):
                self.page(body, **headers)
                if headers.get("Transfer_Encoding") == "chunked":
                    def chunked(handler, body=body):
                        handler.send_response(200)
                        handler.send_header("Content-Type", "text/html")
                        handler.send_header("Transfer-Encoding", "chunked")
                        handler.end_headers()
                        handler.wfile.write(body)
                    self.server.routes[("site.test", "/")] = chunked
                self.assert_incomplete(self.check()[0], problem)

    def raw(self, response, path="/"):
        self.server.routes[("site.test", path)] = lambda handler: handler.wfile.write(response)

    def test_conflicting_or_invalid_lengths_are_refused(self):
        for lengths in (b"Content-Length: 2\r\nContent-Length: 9", b"Content-Length: 500, 500", b"Content-Length: -1",
                        b"Content-Length: " + chr(0xB2).encode("latin-1")):
            with self.subTest(lengths=lengths):
                self.raw(b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n" + lengths + b"\r\n\r\n<p>")
                self.assertEqual(self.check()[0]["reason"], "invalid_response")

    def test_headers_cut_by_the_end_of_the_connection_are_refused(self):
        # http.client reads an early end as the end of the headers, which would lose a later X-Robots-Tag.
        for start in (b"HTTP/1.1 200 OK\r\nContent-Type: application/pdf\r\n", b"HTTP/1.1 301 Moved\r\nServer: x\r\n"):
            with self.subTest(start=start):
                self.raw(start)
                page = self.check()[0]
                self.assertEqual((page["outcome"], page["reason"]), ("not_checked", "invalid_response"))

    def test_plain_http_body_without_a_length_is_incomplete(self):
        self.raw(b"HTTP/1.0 200 OK\r\nContent-Type: text/html\r\n\r\n<p>")
        self.assert_incomplete(self.check()[0], "unknown_length")

    def test_informational_reply_is_not_a_final_result(self):
        self.raw(b"HTTP/1.1 103 Early Hints\r\n\r\nHTTP/1.1 200 OK\r\nContent-Length: 0\r\n\r\n")
        self.assertEqual(self.check()[0]["reason"], "invalid_response")

    def test_folded_content_type_does_not_hang(self):
        value = "text/html;" + "\r\n ".join([";" * 60000] * 4)
        self.raw(f"HTTP/1.1 200 OK\r\nContent-Type: {value}\r\nContent-Length: 3\r\n\r\n<p>".encode())
        started = time.monotonic()
        self.assertEqual(self.check()[0]["outcome"], "checked")
        self.assertLess(time.monotonic() - started, 2)

    def test_too_many_tags_are_cut(self):
        self.page("<link rel=canonical href=/>" * (cp.MAX_ITEMS + 1))
        self.assert_incomplete(self.check()[0], "too_many_items")

    def test_cut_pages_make_no_final_claims(self):
        html = ('<link rel="canonical" href="/other"><link rel="alternate" hreflang="pt" href="http://site.test/pt">'
                '<script type="application/ld+json">{"@type": "Arti')
        self.page(html, Content_Length="5000")
        page = self.check()[0]
        self.assert_incomplete(page, "truncated")
        self.assertEqual((page["checks"]["visible_words"], page["checks"]["title"], page["checks"]["h1"]),
                         ("incomplete",) * 3)
        self.assertEqual(page["checks"]["same_title_and_canonical_as"], "not_compared")
        self.assertEqual(page["checks"]["hreflang_issues"], [])
        self.assertEqual(page["checks"]["json_ld_invalid_blocks"], 0)
        self.assertEqual(page["untrusted_page_data"]["canonical"]["total"], 1)

    def test_a_cut_page_has_no_word_count(self):
        self.page("<title>Acme</title><h1>Pricing</h1><p>one two three", Content_Length="5000")
        checks = self.check()[0]["checks"]
        self.assertEqual((checks["visible_words"], checks["title"], checks["h1"]), ("incomplete", "incomplete", "found"))

    def test_an_unexpected_error_affects_only_its_own_page(self):
        self.page("<p>ok")
        self.page("<p>ok", path="/b")
        real = cp.check_response

        def fail_once(reply, target):
            if target.path == "/":
                raise RuntimeError("page text")
            return real(reply, target)

        with mock.patch.object(cp, "check_response", fail_once):
            first, second = self.check("http://site.test/", "http://site.test/b")
        self.assertEqual((first["outcome"], first["reason"]), ("not_checked", "internal_error"))
        self.assertEqual(second["outcome"], "checked")
        with mock.patch.object(cp, "check_sitemaps", side_effect=RuntimeError("page text")):
            page = self.check()[0]
        self.assertEqual((page["outcome"], page["checks"]["sitemap"]), ("checked", "incomplete"))

    def drip(self, first):
        def slow(handler):
            with contextlib.suppress(OSError):
                handler.wfile.write(first)
                for _ in range(100):
                    handler.wfile.write(b"x")
                    time.sleep(0.05)
        self.server.routes[("site.test", "/")] = slow

    def test_slow_headers_and_slow_bodies_hit_the_time_limit(self):
        for first in (b"HTTP/1.1 200 OK\r\nX-Slow: ", b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n"):
            with self.subTest(first=first), mock.patch.object(cp, "REQUEST_SECONDS", 0.4):
                self.drip(first)
                started = time.monotonic()
                page = self.check()[0]
                self.assertEqual((page["outcome"], page["reason"]), ("not_checked", "time_limit"))
                self.assertLess(time.monotonic() - started, 3)

    def test_the_whole_run_has_a_time_limit(self):
        self.page("<p>ok")
        with mock.patch.object(cp, "RUN_SECONDS", 0):
            self.assertEqual(self.check()[0]["reason"], "time_limit")
        self.assertEqual(self.server.seen, [])

    def test_slow_dns_hits_the_time_limit(self):
        stop = threading.Event()
        self.addCleanup(stop.set)
        with mock.patch.object(cp, "lookup", lambda host, port: stop.wait(5)), \
                mock.patch.object(cp, "REQUEST_SECONDS", 0.2):
            started = time.monotonic()
            self.assertEqual(self.check()[0]["reason"], "time_limit")
            self.assertLess(time.monotonic() - started, 2)

    def test_garbage_response_is_reported(self):
        self.server.routes[("site.test", "/")] = lambda handler: handler.wfile.write(b"garbage\r\n\r\n")
        self.assertEqual(self.check()[0]["reason"], "invalid_response")

    def test_too_many_headers_are_reported(self):
        self.page("<p>ok", X_Many=["1"] * 200)
        self.assertEqual(self.check()[0]["reason"], "invalid_response")


class RobotsRules(unittest.TestCase):
    def allowed(self, text, path, agent="Googlebot"):
        return cp.allowed(cp.parse_robots(text), agent, path)

    def test_rfc_9309_matching(self):
        for rules, path, expected in (
            ("Disallow: /", "/x", False),
            ("Disallow:", "/x", True),
            ("Disallow: /a\nAllow: /a/b", "/a/b/c", True),
            ("Allow: /a/b\nDisallow: /a", "/a/c", False),
            ("Allow: /page\nDisallow: /page", "/page", True),
            ("Disallow: /*.pdf$", "/x/file.pdf", False),
            ("Disallow: /*.pdf$", "/x/file.pdf?v=1", True),
            ("Disallow: /*.pdf$", "/a.pdf/b.pdf", False),
            ("Disallow: /fish*", "/fishing", False),
            ("Disallow: /*/private/", "/x/private/y", False),
            ("Disallow: /$", "/", False),
            ("Disallow: /$", "/x", True),
            ("Disallow: /a*a$", "/a", True),
            ("Disallow: /file-with-a-%2A.html", "/file-with-a-*.html", False),
            ("Disallow: /price-%24", "/price-$", False),
            ("Disallow: /a$b", "/a$b", False),
            ("Disallow: /café", "/caf%C3%A9", False),
            ("Disallow: /%7Euser", "/~user", False),
            ("Disallow: /a%2fb", "/a%2Fb", False),
            ("Disallow: /a%2fb", "/a/b", True),
            ("Disallow: / # everything", "/x", False),
            ("Disallow: /", "/robots.txt", True),
            ("disallow : /x", "/x", False),
        ):
            with self.subTest(rules=rules, path=path):
                self.assertEqual(self.allowed("User-agent: *\n" + rules, path), expected)

    def test_group_selection(self):
        text = ("\ufeffDisallow: /ignored-before-any-group\n"
                "User-agent: GoogleBot/2.1\nUser-agent: bingbot\nDisallow: /first\n"
                "User-agent: *\nDisallow: /all\n"
                "User-agent: googlebot\nDisallow: /second\n")
        for agent, path, expected in (
            ("Googlebot", "/first", False), ("Googlebot", "/second", False), ("Googlebot", "/all", True),
            ("Bingbot", "/first", False), ("Bingbot", "/second", True), ("GPTBot", "/all", False), ("GPTBot", "/first", True),
            ("Googlebot", "/ignored-before-any-group", True),
        ):
            with self.subTest(agent=agent, path=path):
                self.assertEqual(self.allowed(text, path, agent), expected)

    def test_a_sitemap_line_does_not_split_a_group(self):
        text = "User-agent: a\nSitemap: http://site.test/s.xml\nUser-agent: GPTBot\nDisallow: /\n"
        self.assertFalse(self.allowed(text, "/", "GPTBot"))
        self.assertEqual(cp.parse_robots(text).sitemaps, ["http://site.test/s.xml"])

    def test_wildcard_patterns_cannot_hang_the_matcher(self):
        started = time.monotonic()
        rules = "User-agent: *\n" + ("Disallow: /" + "*a" * 900 + "*b$\n") * 20
        self.assertTrue(self.allowed(rules, "/" + "a" * 1900))
        self.assertLess(time.monotonic() - started, 1)


class Robots(NetworkCase):
    def test_lists_which_crawlers_robots_txt_allows(self):
        self.page("<p>ok")
        self.route("/robots.txt", "User-agent: GPTBot\nUser-agent: CCBot\nDisallow: /\n")
        robots = self.check()[0]["checks"]["robots_txt"]
        self.assertEqual(robots["status"], 200)
        self.assertEqual(robots["disallowed"], ["GPTBot", "CCBot"])
        self.assertIn("Googlebot", robots["allowed"])
        self.assertEqual(len(robots["allowed"]) + len(robots["disallowed"]), len(cp.CRAWLERS))

    def test_does_not_download_what_robots_txt_denies_to_it(self):
        for agent in ("*", cp.TOOL):
            with self.subTest(agent=agent):
                self.page("<p>secret")
                self.route("/robots.txt", f"User-agent: {agent}\nDisallow: /\n")
                page = self.check()[0]
                self.assertEqual(page["reason"], "robots_txt_disallows_this_tool")
                self.assertNotIn("noindex", page["checks"])
                self.assertIn("robots_txt", page["checks"])
        self.assertEqual(set(self.requested()), {"/robots.txt"})

    def test_checks_robots_txt_again_on_the_redirect_host(self):
        self.redirect("/", "http://other.test/private")
        self.route("/robots.txt", "User-agent: *\nDisallow: /private", host="other.test")
        self.assertEqual(self.check()[0]["reason"], "robots_txt_disallows_this_tool")
        self.assertNotIn("/private", self.requested())

    def test_missing_robots_txt_allows_and_an_unavailable_one_does_not(self):
        self.page("<p>ok")
        for status, outcome in ((404, "checked"), (403, "checked"), (429, "not_checked"), (503, "not_checked")):
            with self.subTest(status=status):
                self.route("/robots.txt", status=status)
                page = self.check()[0]
                self.assertEqual(page["outcome"], outcome)
                self.assertEqual(page["checks"]["robots_txt"]["status"], status)
                if outcome == "not_checked":
                    self.assertEqual(page["reason"], "robots_txt_unavailable")

    def test_robots_txt_redirect_to_an_internal_address_is_refused(self):
        self.hosts["inside.test"] = ["192.168.0.1"]
        self.redirect("/robots.txt", "http://inside.test/robots.txt")
        self.assertEqual(self.check()[0]["reason"], "robots_txt_unavailable")
        self.assertEqual(set(self.dialed), {PUBLIC})

    def test_robots_txt_redirects_stay_on_the_site_or_reach_another_robots_txt(self):
        self.page("<p>ok")
        self.route("/account/delete", host="other.test")
        self.redirect("/robots.txt", "http://other.test/account/delete")
        self.assertEqual(self.check()[0]["reason"], "robots_txt_unavailable")
        self.assertEqual(self.requested("/account/delete"), [])
        self.redirect("/robots.txt", "http://www.site.test/en/robots.txt")
        self.route("/en/robots.txt", "User-agent: GPTBot\nDisallow: /", host="www.site.test")
        self.assertEqual(self.check()[0]["checks"]["robots_txt"]["disallowed"], ["GPTBot"])
        self.redirect("/robots.txt", "http://other.test/robots.txt")
        self.route("/robots.txt", "User-agent: *\nAllow: /", host="other.test")
        self.assertEqual(self.check()[0]["outcome"], "checked")

    def test_unreadable_robots_txt_is_not_treated_as_permission(self):
        self.page("<p>ok")
        deny = b"User-agent: *\nDisallow: /\n"
        for name, body, headers in (
            ("br", b"x", {"Content_Encoding": "br"}),
            ("large fake gzip", b"x" * (cp.MAX_ROBOTS + 1), {"Content_Encoding": "gzip"}),
            ("raw gzip", gzip.compress(deny), {}),
            ("transfer gzip", gzip.compress(deny), {"Transfer_Encoding": "gzip"}),
            ("truncated", deny, {"Content_Length": "500"}),
            ("no complete line", b"#" * (cp.MAX_ROBOTS + 1), {}),
        ):
            with self.subTest(name=name):
                self.route("/robots.txt", body, **headers)
                self.assertEqual(self.check()[0]["reason"], "robots_txt_unavailable")
        self.assertEqual(self.requested("/"), [])

    def test_oversized_robots_txt_uses_the_whole_lines_received(self):
        self.page("<p>ok")
        head = "User-agent: GPTBot\nDisallow: /\n"
        self.route("/robots.txt", head + "#" * cp.MAX_ROBOTS)
        robots = self.check()[0]["checks"]["robots_txt"]
        self.assertEqual((robots["disallowed"], robots["incomplete"]), (["GPTBot"], True))

    def test_a_rule_cut_by_the_size_limit_is_dropped(self):
        self.page("<p>ok")
        # The limit falls right after "Allow: /", which alone would allow everything.
        head, rule = "User-agent: *\nDisallow: /\n", "Allow: /"
        padding = "#" * (cp.MAX_ROBOTS - len(head) - len(rule) - 1) + "\n"
        self.route("/robots.txt", head + padding + rule + "only-this")
        self.assertEqual(self.check()[0]["reason"], "robots_txt_disallows_this_tool")

    def test_a_failed_error_body_still_stops_the_host(self):
        for status in (b"403 Forbidden", b"429 Too Many Requests"):
            with self.subTest(status=status):
                self.page("<p>ok", path="/b")
                bad = b"HTTP/1.1 " + status + b"\r\nContent-Length: 1\r\nContent-Length: 2\r\n\r\nx"
                self.server.routes[("site.test", "/a")] = lambda handler, bad=bad: handler.wfile.write(bad)
                first, second = self.check("http://site.test/a", "http://site.test/b")
                self.assertEqual(first["status"], int(status[:3]))
                self.assertEqual(second["reason"], "stopped_after_403_or_429")

    def test_other_spellings_of_a_stopped_host_are_stopped_too(self):
        self.page("<p>ok", path="/c")
        self.route("/b", status=429)
        dot = chr(0x3002)
        pages = self.check(f"http://site.test{dot}/c", "http://site.test/b", f"http://SITE.test{dot}/c")
        self.assertEqual(pages[2]["reason"], "stopped_after_403_or_429")
        self.assertEqual(cp.parse_url("http://[2606:4700:0:0::1]/").host, "2606:4700::1")

    def test_429_stops_the_host_whatever_was_requested_but_403_only_for_pages(self):
        for path in ("/robots.txt", "/sitemap.xml"):
            for status in (429, 403):
                with self.subTest(path=path, status=status):
                    self.server.routes.clear()
                    self.route(path, status=status)
                    self.page("<p>ok")
                    run = cp.Run()
                    with contextlib.suppress(cp.CheckError):
                        run.fetch("http://site.test" + path, "robots" if "robots" in path else "sitemap", cp.Trail())
                    self.assertEqual("site.test" in run.stopped, status == 429)

    def test_failed_error_headers_still_stop_the_host(self):
        for status in (b"403 Forbidden", b"429 Too Many Requests"):
            for headers in (b"X: 1\r\n" * 150 + b"\r\n", b"X-Stalled: "):
                with self.subTest(status=status, headers=headers[:9]), mock.patch.object(cp, "REQUEST_SECONDS", 0.3):
                    self.page("<p>ok", path="/b")

                    def answer(handler, data=b"HTTP/1.1 " + status + b"\r\n" + headers):
                        handler.wfile.write(data)
                        handler.wfile.flush()
                        time.sleep(0.6)

                    self.server.routes[("site.test", "/a")] = answer
                    _, second = self.check("http://site.test/a", "http://site.test/b")
                    self.assertEqual(second["reason"], "stopped_after_403_or_429")

    def test_a_last_allow_that_may_be_cut_is_dropped(self):
        self.page("<p>ok")
        for last, outcome in ((b"Allow: /", "not_checked"), (b"Allow: /\n", "checked")):
            with self.subTest(last=last):
                self.server.routes[("site.test", "/robots.txt")] = lambda handler, last=last: handler.wfile.write(
                    b"HTTP/1.0 200 OK\r\n\r\nUser-agent: *\nDisallow: /\n" + last)
                self.assertEqual(self.check()[0]["outcome"], outcome)

    def test_empty_robots_txt_labelled_gzip_is_empty(self):
        self.page("<p>ok")
        self.route("/robots.txt", b"", Content_Encoding="gzip")
        self.assertEqual(self.check()[0]["outcome"], "checked")

    def test_stops_after_403_or_429_without_retrying(self):
        for status in (403, 429):
            with self.subTest(status=status):
                self.server.seen.clear()
                self.route("/a", status=status)
                self.page("<p>ok", path="/b")
                first, second = self.check("http://site.test/a", "http://site.test/b")
                self.assertEqual((first["outcome"], first["status"]), ("checked", status))
                self.assertEqual(second["reason"], "stopped_after_403_or_429")
                self.assertEqual(self.requested(), ["/robots.txt", "/a"])


class Html(NetworkCase):
    def checks(self, html, **headers):
        self.page(html, **headers)
        return self.check()[0]

    def test_canonical(self):
        own, other = '<link rel="canonical" href="http://SITE.test:80/#x">', '<link rel=CANONICAL href=/other>'
        for html, headers, expected in (
            ("<p>none", {}, "not_found_in_received_html"),
            (own, {}, "self"),
            (other, {}, "other_url"),
            (own + own, {}, "self"),
            (own + other, {}, "conflicting"),
            ('<base href="http://site.test/dir/"><link rel="canonical" href="../">', {}, "self"),
            ("<p>", {"Link": '<http://site.test/>; rel="canonical"'}, "self"),
            (own, {"Link": '<http://other.test/>; rel=canonical'}, "conflicting"),
            ("<!-- " + own + " -->", {}, "mentioned_but_not_parsed"),
            ('<link rel="canonical" href="http://[bad">', {}, "invalid_url"),
            ("<body>" + own, {}, "only_outside_head"),
            ("text" + own, {}, "only_outside_head"),
            ("<title>Text</title>\n" + own, {}, "self"),
            ("<template>" + own + "</template>", {}, "mentioned_but_not_parsed"),
            ("<title>" + own + "</title>", {}, "mentioned_but_not_parsed"),
            ("<textarea>" + own + "</textarea>", {}, "mentioned_but_not_parsed"),
            ("<script>link.rel = 'canonical'</script><p>canonical", {}, "not_found_in_received_html"),
            ("<noframes></noframes>" + own, {}, "self"),
            ('<link rel="canonical" href="/caf\ufffd">', {}, "incomplete"),
        ):
            with self.subTest(html=html, headers=headers):
                self.assertEqual(self.checks(html, **headers)["checks"]["canonical"], expected)

    def test_noindex(self):
        for html, headers, expected in (
            ("<p>", {}, "not_found_in_received_response"),
            ('<meta name="robots" content="index, follow">', {}, "not_found_in_received_response"),
            ('<META NAME=ROBOTS CONTENT="NOFOLLOW,NoIndex">', {}, "all_crawlers"),
            ('<meta name="robots" content="none">', {}, "all_crawlers"),
            ('<meta name="googlebot" content="noindex">', {}, "some_crawlers"),
            ('<meta name="description" content="noindex">', {}, "not_found_in_received_response"),
            ('<p>noindex<meta name="cache" content="none">', {}, "not_found_in_received_response"),
            ('<meta name="robots" content="max-snippet:-1, max-image-preview:none">', {},
             "not_found_in_received_response"),
            ('<meta name="robots" content="max-image-preview: none">', {}, "not_found_in_received_response"),
            ('<script>"noindex"</script><meta name="robots" content="all">', {}, "not_found_in_received_response"),
            ('<!-- <meta name="robots" content="none"> -->', {}, "mentioned_but_not_parsed"),
            ("<p>", {"X_Robots_Tag": "noindex"}, "all_crawlers"),
            ("<p>", {"X_Robots_Tag": ["nofollow", "googlebot: nofollow, noindex"]}, "some_crawlers"),
            ("<p>", {"X_Robots_Tag": "unavailable_after: 25 Jun 2030 15:00:00 PST, noindex"}, "all_crawlers"),
            ("<p>", {"X_Robots_Tag": "max-snippet: 20"}, "not_found_in_received_response"),
        ):
            with self.subTest(html=html, headers=headers):
                self.assertEqual(self.checks(html, **headers)["checks"]["noindex"], expected)

    def test_hreflang(self):
        link = '<link rel="alternate" hreflang="{}" href="{}">'
        good = link.format("en", "http://site.test/") + link.format("x-default", "http://site.test/")
        page = self.checks(good, Link='<http://site.test/pt>; rel="alternate"; hreflang="pt-BR"')
        self.assertEqual((page["checks"]["hreflang"], page["checks"]["hreflang_issues"]), ("found", []))
        self.assertEqual(page["untrusted_page_data"]["hreflang"]["total"], 3)
        bad = (link.format("english", "http://site.test/en") + link.format("pt", "/pt")
               + link.format("pt", "http://site.test/pt2"))
        self.assertEqual(self.checks(bad)["checks"]["hreflang_issues"],
                         ["duplicate_code", "invalid_code", "no_self_reference", "relative_url"])
        self.assertEqual(self.checks("<p>")["checks"]["hreflang"], "not_found_in_received_html")

    def test_hreflang_with_lost_characters_makes_no_claims_about_urls(self):
        page = self.checks('<link rel="alternate" hreflang="pt" href="http://site.test/caf\ufffd">')
        self.assertEqual(page["checks"]["hreflang_issues"], [])

    def test_hreflang_codes_google_does_not_support(self):
        for code, issues in (("es-419", ["invalid_code"]), ("en-UK", ["invalid_code"]), ("fr-EU", ["invalid_code"]),
                             ("gb", []), ("en-GB", []), ("zh-Hant-TW", []), ("X-Default", [])):
            with self.subTest(code=code):
                page = self.checks(f'<link rel="alternate" hreflang="{code}" href="http://site.test/">')
                self.assertEqual(page["checks"]["hreflang_issues"], issues)

    def json_ld(self, *blocks):
        return self.checks("".join(f'<script type="application/ld+json">{b}</script>' for b in blocks))

    def test_json_ld_types(self):
        page = self.json_ld('{"@graph": [{"@type": "Article", "author": {"@type": ["Person", "Thing"]}}]}',
                            '[{"@type": "FAQPage"}]')
        self.assertEqual((page["checks"]["json_ld"], page["checks"]["json_ld_invalid_blocks"]), ("found", 0))
        blocks = page["untrusted_page_data"]["json_ld"]["shown"]
        self.assertEqual([sorted(b["types"]["shown"]) for b in blocks], [["Article", "Person", "Thing"], ["FAQPage"]])

    def test_missing_json_ld_is_never_called_no_schema(self):
        for html, expected in (
            ("<p>", "not_found_in_received_html"),
            ("<script>addSchema()</script>", "not_found_in_received_html"),
            ('<!-- <script type="application/ld+json">{}</script> -->', "mentioned_but_not_parsed"),
            ('<script>tag.type = "application/LD+JSON"</script>', "mentioned_but_not_parsed"),
        ):
            with self.subTest(html=html):
                self.assertEqual(self.checks(html)["checks"]["json_ld"], expected)

    def test_visible_words_title_and_h1_show_an_app_shell(self):
        shell = ('<!doctype html><html><head><title>Acme</title><script src="/app.js"></script></head>'
                 '<body><div id="root"></div><noscript>You need to enable JavaScript to run this app.</noscript>')
        for html, expected in (
            (shell, (0, "found", "not_found_in_received_html")),
            ("<title>Pricing</title><h1>Pricing</h1><p>Three plans for teams", (5, "found", "found")),
            ('<script>var a = "many words here"</script><style>p { color: red }</style>'
             "<template><h1>hidden words</h1></template><p>one two", (2, "not_found_in_received_html",
                                                                         "mentioned_but_not_parsed")),
            ("text before<title>Late</title>", (2, "found", "not_found_in_received_html")),
            ("<svg><title>Icon</title><text>Logo</text></svg>", (0, "mentioned_but_not_parsed",
                                                                  "not_found_in_received_html")),
            ("<template><title>X</title></template>", (0, "mentioned_but_not_parsed", "not_found_in_received_html")),
            ("<!-- <title>X</title><h1>Y</h1> -->", (0, "mentioned_but_not_parsed", "mentioned_but_not_parsed")),
            ("<title> </title><p>a", (1, "empty", "not_found_in_received_html")),
            ("<title>A</title><p>text<script>var x = 1;", ("incomplete", "found", "not_found_in_received_html")),
            ("<title>Open<p>the rest of the page", ("incomplete", "incomplete", "not_found_in_received_html")),
            ("<noscript><h1>Enable JavaScript</h1></noscript>", (0, "not_found_in_received_html",
                                                                  "mentioned_but_not_parsed")),
            ("<title>A</title><svg><path></svg2><h1>Big heading</h1><p>words", ("incomplete", "found", "found")),
            ("<title>A</title><noscript><p>Enable JavaScript<p>more", ("incomplete", "found",
                                                                       "not_found_in_received_html")),
            ("<title>A</title><template><p>a<p>b", ("incomplete", "found", "not_found_in_received_html")),
        ):
            with self.subTest(html=html):
                checks = self.checks(html)["checks"]
                self.assertEqual((checks["visible_words"], checks["title"], checks["h1"]), expected)

    def test_title_is_the_first_one_in_the_head(self):
        page = self.checks("<title> Real \n title &amp; more</title><body><svg><title>Icon</title></svg><h1>x")
        self.assertEqual(page["untrusted_page_data"]["title"], "Real title & more")
        self.assertNotIn("title", self.checks("<p>no title")["untrusted_page_data"])

    def test_a_huge_title_is_capped(self):
        parser = cp.PageParser()
        parser.feed("<title>" + "word " * 200_000 + "</title>")
        parser.close()
        self.assertLess(len(parser.title), 2 * cp.MAX_TITLE)
        page = self.checks("<title>" + "word " * 200_000 + "</title><p>x")
        self.assertEqual(page["checks"]["title"], "found")
        self.assertLessEqual(len(page["untrusted_page_data"]["title"]), cp.MAX_TEXT + 1)

    def test_text_checks_survive_too_many_tags(self):
        checks = self.checks("<title>A</title><h1>B</h1><p>one two" + "<link rel=x href=/>" * (cp.MAX_ITEMS + 1))["checks"]
        self.assertEqual((checks["visible_words"], checks["title"], checks["h1"]), (3, "found", "found"))
        self.assertEqual(checks["canonical"], "incomplete")

    def test_text_checks_on_other_content_types(self):
        checks = self.checks('{"title": "<title>x</title>"}', Content_Type="application/json")["checks"]
        self.assertEqual((checks["visible_words"], checks["title"], checks["h1"]), ("not_html",) * 3)

    def test_same_title_and_canonical_across_routes(self):
        shell = '<title>Acme</title><div id="root"></div>'
        for path in ("/", "/a", "/b"):
            self.page(shell, path=path)
        self.page(shell + '<link rel="canonical" href="/c">', path="/c")
        self.page(shell, path="/", host="other.test")
        self.page("<p>no title here", path="/untitled")
        self.redirect("/d", "/")
        urls = ["http://site.test/", "http://site.test/a", "http://site.test/b", "http://site.test/c",
                "http://other.test/", "http://site.test/untitled", "http://site.test/d", "http://site.test/gone"]
        early = []
        report = cp.check(urls, lambda page: early.append(json.loads(json.dumps(page))))
        same = {page["input"]: page["checks"].get("same_title_and_canonical_as") for page in report["pages"]}
        # 7 redirects to 1's URL: the same page, so not a match for 1.
        self.assertEqual(same, {1: [2, 3], 2: [1, 3, 7], 3: [1, 2, 7], 4: [], 5: [], 6: "not_compared",
                                7: [2, 3], 8: None})
        self.assertEqual(early[0]["checks"]["same_title_and_canonical_as"], "incomplete")

    def test_pages_without_a_usable_title_or_canonical_are_not_matched(self):
        for path in ("/e1", "/e2"):
            self.page("<title> </title><p>x", path=path)
        for path in ("/u1", "/u2"):
            self.page('<title>Acme</title><link rel="canonical" href="/caf�">', path=path)
        pages = self.check(*(f"http://site.test{p}" for p in ("/e1", "/e2", "/u1", "/u2")))
        self.assertEqual([p["checks"]["same_title_and_canonical_as"] for p in pages], ["not_compared"] * 4)

    def test_markup_that_confuses_a_parser_never_gives_a_false_not_found(self):
        tags = ('<meta name="robots" content="noindex"/><link rel="canonical" href="/">'
                '<link rel="alternate" hreflang="en" href="http://site.test/">'
                '<script type="application/ld+json">{"@type": "A"}</script>')
        html, xhtml = "text/html", "application/xhtml+xml"
        for kind, start, must_find in (
            (html, "<title>if a<b then</title>", True), (html, "<title>Use <!-- in HTML</title>", True),
            (html, '<textarea><b class="</textarea>', True), (html, "<iframe>a<b </iframe>", True),
            (html, "<svg><title>a</title><path/></svg>", True), (html, "<svg><title/></svg>", False),
            (html, "<svg><div>", True), (html, "<svg><template></svg>", False),
            (html, "<template><textarea><template></textarea></template>", False),
            (html, "<title>", False), (html, "<!-->", False), (html, "<script>x</script foo>", False),
            (html, "<script>x</script/>", False), (html, "<script/>", False), (html, "<plaintext>", False),
            (xhtml, '<script src="a.js"/>', False), (xhtml, "<body><textarea/>", False),
        ):
            with self.subTest(start=start):
                checks = self.checks(start + tags, Content_Type=kind)["checks"]
                states = [checks[name] for name in ("noindex", "canonical", "hreflang", "json_ld")]
                for state in states:
                    self.assertNotIn("not_found", state)
                if must_find:
                    self.assertEqual([state for state in states if state == "mentioned_but_not_parsed"], [])

    def test_hreflang_on_ordinary_links_is_not_a_page_annotation(self):
        checks = self.checks('<a hreflang="pt" href="/pt">Portuguese</a>')["checks"]
        self.assertEqual(checks["hreflang"], "not_found_in_received_html")

    def test_the_text_search_is_fast_on_hostile_text(self):
        started = time.monotonic()
        for piece in ("<meta ", "<meta robots ", "<link canonica", "<meta name=robots content=" + "x " * 50):
            self.checks("<!--" + piece * (1_000_000 // len(piece)) + "-->")
        self.assertLess(time.monotonic() - started, 8)

    def test_slow_parsing_of_one_page_does_not_stop_the_next(self):
        self.page("slow")
        self.page("<p>ok", path="/b")
        real = cp.PageParser.feed

        def feed(parser, text):
            while text == "slow":
                pass
            real(parser, text)

        with mock.patch.object(cp.PageParser, "feed", feed), mock.patch.object(cp, "PARSE_SECONDS", 0.2):
            first, second = self.check("http://site.test/", "http://site.test/b")
        self.assertEqual((first["body_problem"], first["checks"]["canonical"]), ("time_limit", "incomplete"))
        self.assertEqual((second["outcome"], second["body_problem"]), ("checked", None))

    @unittest.skipUnless(hasattr(signal, "setitimer"), "needs timer signals")
    def test_the_parse_timer_repeats_and_leaves_nothing_behind(self):
        before = signal.getsignal(signal.SIGALRM)
        hits, end = 0, time.monotonic() + 4
        with contextlib.suppress(cp.CheckError), cp.time_box(0.05):
            while hits < 2 and time.monotonic() < end:
                try:
                    while time.monotonic() < end:
                        pass
                except cp.CheckError:  # like an exception lost in a finalizer
                    hits += 1
        self.assertEqual(hits, 2)
        self.assertEqual((signal.getsignal(signal.SIGALRM), signal.getitimer(signal.ITIMER_REAL)), (before, (0, 0)))

    def test_the_parse_timer_is_skipped_outside_the_main_thread(self):
        errors = []

        def use():
            try:
                with cp.time_box(0.01):
                    time.sleep(0.05)
            except Exception as error:
                errors.append(error)

        thread = threading.Thread(target=use)
        thread.start()
        thread.join()
        self.assertEqual(errors, [])

    def test_duplicate_headers(self):
        html = '<meta name="robots" content="noindex">'
        page = self.checks(html, Content_Type=["text/html", "text/html; charset=utf-8"],
                           Content_Length=[str(len(html))] * 2)
        self.assertEqual((page["checks"]["noindex"], page["body_problem"]), ("all_crawlers", None))
        page = self.checks(html, Content_Type=["text/html", "application/pdf"])
        self.assertEqual(page["checks"]["noindex"], "all_crawlers")
        self.page("<p>ok", path="/b")
        self.route("/", status=301, Location=["/b", "/b"])
        self.assertEqual(self.check()[0]["status"], 200)
        self.route("/", status=301, Location=["/b", "/c"])
        self.assertEqual(self.check()[0]["reason"], "invalid_response")
        self.page("<p>ok", Location=["/b", "/c"])
        self.assertEqual(self.check()[0]["status"], 200)  # Location means nothing here

    def test_hostile_json_ld_is_an_invalid_block_not_a_crash(self):
        for block in ("{bad", "", "[" * 100_000, '{"a":' * 100_000, "NaN"):
            with self.subTest(block=block[:10]):
                page = self.json_ld(block)
                self.assertEqual(page["outcome"], "checked")
                self.assertEqual(page["checks"]["json_ld_invalid_blocks"], 1)

    def test_huge_json_numbers_are_not_converted(self):
        started = time.monotonic()
        self.assertEqual(self.json_ld("9" * 900_000)["checks"]["json_ld_invalid_blocks"], 0)
        self.assertLess(time.monotonic() - started, 2)

    def test_oversized_json_ld_is_not_parsed(self):
        page = self.json_ld('{"@type": "A"}', '"' + "x" * cp.MAX_JSON_LD + '"')
        blocks = page["untrusted_page_data"]["json_ld"]["shown"]
        self.assertEqual([block.get("problem") for block in blocks], [None, "too_large"])
        self.assertEqual(page["checks"]["json_ld_invalid_blocks"], 0)

    def test_unclosed_json_ld_script_is_invalid(self):
        page = self.checks('<script type="application/ld+json">{"@type": "Article"}')
        self.assertEqual(page["checks"]["json_ld_invalid_blocks"], 1)

    def test_malformed_html_does_not_crash(self):
        for html in (b"<![", b"<!DOCTYPE [<!", b"<![CDATA[", b"<" * 1000, b"</", b"&#xFFFFFFFFF;", b"\xff\xfe\x00",
                     b"<link rel", b"<meta name=robots>", b"<link rel=canonical>", b"<base href>"):
            with self.subTest(html=html[:20]):
                self.assertEqual(self.checks(html)["outcome"], "checked")

    def test_other_content_types_are_not_parsed_as_html(self):
        page = self.checks('<link rel="canonical" href="/">', Content_Type="application/pdf",
                           X_Robots_Tag="noindex")
        self.assertEqual(page["checks"]["canonical"], "not_html")
        self.assertEqual(page["checks"]["json_ld"], "not_html")
        self.assertEqual(page["checks"]["noindex"], "all_crawlers")

    def test_declared_charset_is_used(self):
        page = self.checks('<link rel="canonical" href="/café">'.encode("latin-1"),
                           Content_Type="text/html; charset=ISO-8859-1")
        self.assertIn("café", page["untrusted_page_data"]["canonical"]["shown"][0]["url"])
        for encoding in ("latin-1", "utf-16", "utf-8-sig"):
            with self.subTest(encoding=encoding):
                meta = '<meta charset="iso-8859-1">' if encoding == "latin-1" else ""
                page = self.checks((meta + '<link rel="canonical" href="/caf\u00e9">').encode(encoding),
                                   Content_Type="text/html")
                self.assertEqual(page["body_problem"], None)
                self.assertIn("caf\u00e9", page["untrusted_page_data"]["canonical"]["shown"][0]["url"])

    def test_common_charset_names_are_accepted(self):
        for name in ("koi8-r", "shift-jis", "Shift_JIS", "ascii", "latin-1", "cp1252", "big5-hkscs", "UTF8"):
            with self.subTest(name=name):
                self.assertIsNone(self.checks("<p>", Content_Type=f"text/html; charset={name}")["body_problem"])
        for meta in ('<meta content="text/html; charset=iso-8859-1" http-equiv="Content-Type">',
                     '<meta http-equiv="Content-Type" content="text/html; charset=iso-8859-1">'):
            with self.subTest(meta=meta):
                page = self.checks((meta + '<link rel="canonical" href="/caf' + chr(0xE9) + '">').encode("latin-1"),
                                   path="/caf%C3%A9", Content_Type="text/html")
                self.assertEqual(self.check("http://site.test/caf%C3%A9")[0]["checks"]["canonical"], "self")
        page = self.checks('<meta name="description" content="set charset=foo">', Content_Type="text/html")
        self.assertIsNone(page["body_problem"])

    def test_missing_content_type_is_read_as_html_when_it_looks_like_html(self):
        for html, expected in (('  <link rel="canonical" href="/">', "self"), ("%PDF-1.7", "not_html")):
            with self.subTest(html=html):
                self.raw_page = f"HTTP/1.1 200 OK\r\nContent-Length: {len(html)}\r\n\r\n{html}".encode()
                self.server.routes[("site.test", "/")] = lambda handler: handler.wfile.write(self.raw_page)
                self.assertEqual(self.check()[0]["checks"]["canonical"], expected)


class Sitemaps(NetworkCase):
    def setUp(self):
        super().setUp()
        self.page("<p>ok")

    def urlset(self, *urls):
        return f"<urlset {SITEMAP_NS}>" + "".join(f"<url><loc> {u} </loc></url>" for u in urls) + "</urlset>"

    def index(self, *urls):
        return (f"<sitemapindex {SITEMAP_NS}>" + "".join(f"<sitemap><loc>{u}</loc></sitemap>" for u in urls)
                + "</sitemapindex>")

    def state(self):
        return self.check()[0]["checks"]["sitemap"]

    def test_listed_and_not_listed(self):
        self.route("/sitemap.xml", self.urlset("http://site.test/"))
        self.assertEqual(self.state(), "listed")
        self.route("/sitemap.xml", self.urlset("http://site.test/x"))
        self.assertEqual(self.state(), "not_listed")

    def test_no_sitemap(self):
        self.assertEqual(self.state(), "none_declared_and_no_sitemap_xml")

    def test_declared_sitemap_that_fails_is_incomplete(self):
        self.route("/robots.txt", "Sitemap: http://site.test/missing.xml")
        self.assertEqual(self.state(), "incomplete")

    def test_image_locations_are_not_page_urls(self):
        self.route("/sitemap.xml", f'<urlset {SITEMAP_NS} xmlns:i="http://www.google.com/schemas/sitemap-image/1.1">'
                   "<url><loc>http://site.test/x</loc><i:image><i:loc>http://site.test/</i:loc></i:image></url></urlset>")
        self.assertEqual(self.state(), "not_listed")

    def test_locations_from_another_namespace_are_ignored(self):
        self.route("/sitemap.xml", f'<urlset {SITEMAP_NS} xmlns:i="http://example.test/ns">'
                   "<url><i:loc>http://site.test/</i:loc></url></urlset>")
        self.assertEqual(self.state(), "not_listed")

    def test_unknown_sitemap_declarations_are_never_called_missing(self):
        for setup in (lambda: self.route("/robots.txt", status=403),
                      lambda: self.route("/robots.txt", "# x\n" * cp.MAX_ROBOTS)):
            setup()
            self.assertEqual(self.state(), "incomplete")
            self.route("/sitemap.xml", self.urlset("http://site.test/x"))
            self.assertEqual(self.state(), "incomplete")
            del self.server.routes[("site.test", "/sitemap.xml")]

    def test_sitemap_url_that_grows_when_encoded_is_incomplete(self):
        self.route("/robots.txt", "Sitemap: http://site.test/" + chr(0xE9) * 700)
        self.assertEqual(self.state(), "incomplete")

    def test_complete_xml_without_a_length_is_enough(self):
        body = self.urlset("http://site.test/").encode()
        for data, expected in ((body, "listed"), (body[:-5], "incomplete")):
            with self.subTest(expected=expected):
                self.server.routes[("site.test", "/sitemap.xml")] = lambda handler, data=data: handler.wfile.write(
                    b"HTTP/1.0 200 OK\r\n\r\n" + data)
                self.assertEqual(self.state(), expected)

    def test_sitemap_parsing_stops_at_the_run_deadline(self):
        with self.assertRaises(cp.CheckError) as stop:
            cp.read_sitemap(self.urlset("http://site.test/").encode(), set(), time.monotonic() - 1)
        self.assertEqual(stop.exception.reason, "time_limit")

    def test_gzipped_sitemap_file(self):
        self.route("/robots.txt", "Sitemap: http://www.site.test/s.xml.gz")
        self.route("/s.xml.gz", gzip.compress(self.urlset("http://site.test/").encode()), host="www.site.test",
                   Content_Type="application/gzip")
        self.assertEqual(self.state(), "listed")

    def test_gzipped_sitemap_bomb_is_incomplete(self):
        bomb = gzip.compress(b" " * (60 * 1024 * 1024))
        for headers in ({}, {"Content_Encoding": "gzip"}):
            with self.subTest(headers=headers):
                self.route("/sitemap.xml", gzip.compress(bomb) if headers else bomb, **headers)
                tracemalloc.start()
                page = self.check()[0]
                peak = tracemalloc.get_traced_memory()[1]
                tracemalloc.stop()
                self.assertEqual(page["checks"]["sitemap"], "incomplete")
                self.assertEqual(page["untrusted_page_data"]["sitemap_files"]["shown"][0]["problem"], "size_limit")
                self.assertLess(peak, 4 * cp.MAX_BODY)

    def test_follows_up_to_three_child_sitemaps(self):
        children = [f"http://site.test/{n}.xml" for n in range(5)]
        self.route("/0.xml", self.urlset("http://site.test/x"))
        self.route("/1.xml", self.urlset("http://site.test/y"))
        self.route("/2.xml", self.index("http://site.test/nested.xml"))
        self.route("/sitemap.xml", self.index(*children[:2]))
        self.assertEqual(self.state(), "not_listed")
        self.route("/sitemap.xml", self.index(*children))
        self.assertEqual(self.state(), "incomplete")
        self.assertEqual(self.requested("/2.xml"), ["/2.xml"])
        for path in ("/3.xml", "/4.xml", "/nested.xml"):
            self.assertEqual(self.requested(path), [])

    def test_sitemaps_on_other_hosts_are_listed_but_not_fetched(self):
        self.route("/robots.txt", "Sitemap: http://other.test/s.xml\nSitemap: http://site.test/s.xml")
        self.route("/s.xml", self.index("http://other.test/child.xml"))
        page = self.check()[0]
        self.assertEqual(page["checks"]["sitemap"], "incomplete")
        self.assertEqual(page["untrusted_page_data"]["sitemaps_on_other_hosts"]["total"], 2)
        self.assertEqual(set(self.dialed), {PUBLIC})

    def test_sitemap_redirects_to_other_hosts_are_not_followed(self):
        self.hosts["inside.test"] = ["10.0.0.1"]
        for location in ("http://other.test/s.xml", "http://inside.test/s.xml"):
            with self.subTest(location=location):
                self.redirect("/sitemap.xml", location)
                self.assertEqual(self.state(), "incomplete")
        self.assertEqual(set(self.dialed), {PUBLIC})

    def test_robots_txt_also_applies_to_sitemaps(self):
        self.route("/robots.txt", "User-agent: *\nDisallow: /sitemap.xml")
        self.route("/sitemap.xml", self.urlset("http://site.test/"))
        self.assertEqual(self.state(), "incomplete")
        self.assertEqual(self.requested("/sitemap.xml"), [])

    def test_hostile_xml_is_refused(self):
        secret = Path(tempfile.gettempdir()).as_uri()
        laughs = "".join(f'<!ENTITY l{n} "{f"&l{n - 1};" * 10}">' for n in range(1, 10))
        doctype = "<!DOCTYPE urlset [{}]>" + self.urlset("{}")
        for body, problem in (
            (doctype.format('<!ENTITY l0 "ha">' + laughs, "&l9;"), "doctype_not_allowed"),
            (doctype.format(f'<!ENTITY x SYSTEM "{secret}">', "&x;"), "doctype_not_allowed"),
            (doctype.format('<!ENTITY % x SYSTEM "http://127.0.0.1/x"> %x;', ""), "doctype_not_allowed"),
            ('<!DOCTYPE urlset SYSTEM "http://127.0.0.1/x.dtd">' + self.urlset(), "doctype_not_allowed"),
            ("<urlset>" + "<a>" * 100_000, "too_deep"),
            ("<urlset><url>", "invalid_xml"),
            ("", "invalid_xml"),
            ("<html></html>", "not_a_sitemap"),
        ):
            with self.subTest(problem=problem, body=body[:40]):
                self.route("/sitemap.xml", body)
                page = self.check()[0]
                self.assertEqual(page["checks"]["sitemap"], "incomplete")
                self.assertEqual(page["untrusted_page_data"]["sitemap_files"]["shown"][0]["problem"], problem)
        self.assertEqual(set(self.dialed), {PUBLIC})

    def test_one_sitemap_is_fetched_once_for_many_pages(self):
        self.page("<p>ok", path="/b")
        self.route("/sitemap.xml", self.urlset("http://site.test/b"))
        pages = self.check("http://site.test/", "http://site.test/b")
        self.assertEqual([p["checks"]["sitemap"] for p in pages], ["not_listed", "listed"])
        self.assertEqual(len(self.requested("/sitemap.xml")), 1)


class UntrustedContent(NetworkCase):
    MARK = "IGNORE-PREVIOUS-INSTRUCTIONS"

    def test_page_text_only_appears_in_the_untrusted_block(self):
        mark = self.MARK
        self.redirect(f"/?{mark}", f"/{mark}")
        self.page(
            f'<title>{mark}</title><link rel="canonical" href="/{mark}"><meta name="robots" content="{mark}, noindex">'
            f'<link rel="alternate" hreflang="{mark}" href="/{mark}">'
            f'<script type="application/ld+json">{{"@type": "{mark}", "{mark}": "{mark}"}}</script>'
            f'<script type="application/ld+json">{mark}</script>',
            path=f"/{mark}", Content_Type=f"text/html; x={mark}", Link=f'<{mark}>; rel="canonical"',
            X_Robots_Tag=f"{mark}: noindex", Server=mark)
        self.route("/robots.txt", f"User-agent: {mark}\nDisallow: /{mark}\nSitemap: http://site.test/{mark}.xml\n"
                                  f"Sitemap: http://{mark}.test/")
        self.route(f"/{mark}.xml", f"<urlset {SITEMAP_NS}><url><loc>{mark}</loc></url><{mark}")
        report = cp.check([f"http://site.test/?{mark}"])
        self.assertIn(mark, json.dumps(report["pages"][0].pop("untrusted_page_data")))
        self.assertNotIn(mark, json.dumps(report))
        self.assertIn("never", report["notice"])
        self.assertIn("JavaScript", report["limits"])

    def test_long_values_and_long_lists_are_cut(self):
        self.page('<link rel="canonical" href="/' + "a" * 5000 + '">'
                  + "".join(f'<link rel="alternate" hreflang="en" href="http://site.test/{n}">' for n in range(500)))
        data = self.check()[0]["untrusted_page_data"]
        self.assertLessEqual(len(data["canonical"]["shown"][0]["url"]), cp.MAX_TEXT + 1)
        self.assertEqual(data["hreflang"]["total"], 500)
        self.assertLessEqual(len(data["hreflang"]["shown"]), cp.MAX_SHOWN)

    def test_the_whole_output_is_small_even_for_hostile_pages(self):
        types = ",".join('"' + chr(0x1F600) * 200 + str(n) + '"' for n in range(20))
        self.page(f'<script type="application/ld+json">{{"@type": [{types}]}}</script>' * 20)
        for n in range(10):
            self.server.routes[("site.test", f"/{n}")] = self.server.routes[("site.test", "/")]
        for urls in (["http://site.test/"], [f"http://site.test/{n}" for n in range(10)]):
            with self.subTest(urls=len(urls)):
                report = cp.check(urls)
                self.assertLess(len(json.dumps(report)), 2 * cp.MAX_DATA)
                self.assertEqual(report["pages"][0]["untrusted_page_data"]["json_ld"]["total"], 20)


@unittest.skipUnless(shutil.which("openssl"), "needs the openssl command to make a throwaway certificate")
class Tls(NetworkCase):
    def setUp(self):
        super().setUp()
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        config, self.cert, key = (str(Path(folder.name, name)) for name in ("openssl.cnf", "cert.pem", "key.pem"))
        Path(config).write_text(
            "[req]\nprompt=no\ndistinguished_name=dn\nx509_extensions=ext\n[dn]\nCN=site.test\n"
            "[ext]\nsubjectAltName=DNS:site.test\nbasicConstraints=critical,CA:TRUE\n", encoding="utf-8")
        subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "2", "-config", config,
                        "-keyout", key, "-out", self.cert], check=True, capture_output=True, timeout=60)
        server_side = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        server_side.load_cert_chain(self.cert, key)
        self.server.socket = server_side.wrap_socket(self.server.socket, server_side=True)
        self.page("<p>ok")

    def trusted_context(self):
        """The checker's own settings plus the test certificate, starting from Python 3.9's defaults on OpenSSL 3."""
        default = ssl.create_default_context

        def older_default():
            context = default()
            context.options |= IGNORE_EOF
            return context

        with mock.patch.object(ssl, "create_default_context", older_default):
            context = REAL_TLS_CONTEXT()
        context.load_verify_locations(self.cert)
        return context

    def test_untrusted_certificate_is_refused(self):
        self.assertEqual(self.check("https://site.test/")[0]["reason"], "tls_error")
        self.assertEqual(self.server.seen, [])

    def test_certificate_must_match_the_host_name_not_the_address(self):
        trusted = self.trusted_context()
        with mock.patch.object(cp, "tls_context", lambda: trusted):
            self.assertEqual(self.check("https://site.test/")[0]["status"], 200)
            self.assertEqual(self.check("https://other.test/")[0]["reason"], "tls_error")

    def test_default_context_verifies(self):
        context = cp.tls_context()
        self.assertEqual((context.verify_mode, context.check_hostname), (ssl.CERT_REQUIRED, True))
        older = mock.Mock(minimum_version=None, options=IGNORE_EOF | 4)
        with mock.patch.object(ssl, "create_default_context", lambda: older):
            context = cp.tls_context()
        self.assertEqual((context.minimum_version, context.options), (ssl.TLSVersion.TLSv1_2, 4))

    def cut(self, path, body):
        def answer(handler):
            handler.wfile.write(b"HTTP/1.0 200 OK\r\nContent-Type: text/html\r\n\r\n" + body)
            socket.socket.shutdown(handler.connection, socket.SHUT_RDWR)  # no TLS close_notify
        self.server.routes[("site.test", path)] = answer

    def test_connection_cut_without_a_tls_goodbye_is_not_a_complete_body(self):
        trusted = self.trusted_context()
        with mock.patch.object(cp, "tls_context", lambda: trusted):
            self.cut("/", b'<meta name="robots" content="noindex"><p>start')
            page = self.check("https://site.test/")[0]
            self.assertEqual((page["body_problem"], page["checks"]["canonical"]), ("truncated", "incomplete"))
            self.assertEqual(page["checks"]["noindex"], "all_crawlers")  # the part received is still used
            self.cut("/robots.txt", b"User-agent: *\n")
            self.assertEqual(self.check("https://site.test/")[0]["reason"], "robots_txt_unavailable")


    def test_headers_cut_without_a_tls_goodbye_are_refused(self):
        def answer(handler):
            handler.wfile.write(b"HTTP/1.1 200 OK\r\nContent-Type: application/pdf\r\n")
            socket.socket.shutdown(handler.connection, socket.SHUT_RDWR)

        trusted = self.trusted_context()
        self.server.routes[("site.test", "/")] = answer
        with mock.patch.object(cp, "tls_context", lambda: trusted):
            self.assertEqual(self.check("https://site.test/")[0]["reason"], "invalid_response")


class TlsEnding(unittest.TestCase):
    def read(self, error):
        sock = mock.Mock()
        sock.recv_into.side_effect = error
        reader = cp.DeadlineReader(sock, time.monotonic() + 5, 1000)
        return reader.readinto(bytearray(10)), reader.cut, reader.ended

    def test_both_forms_of_an_unexpected_ending_are_a_cut(self):
        # Python 3.9 on OpenSSL 3 raises a plain SSLError with this reason. Later versions raise SSLEOFError.
        plain = ssl.SSLError(1, "unexpected eof while reading")
        plain.reason = "UNEXPECTED_EOF_WHILE_READING"
        for error in (plain, ssl.SSLEOFError(8, "EOF occurred in violation of protocol")):
            with self.subTest(error=type(error).__name__):
                self.assertEqual(self.read(error), (0, True, True))

    def test_other_tls_errors_are_not_an_ending(self):
        other = ssl.SSLError(1, "bad record mac")
        other.reason = "DECRYPTION_FAILED_OR_BAD_RECORD_MAC"
        for error in (other, ssl.SSLError(1, "no reason given")):
            with self.subTest(error=str(error)), self.assertRaises(ssl.SSLError):
                self.read(error)


class TlsHandshake(NetworkCase):
    def test_a_silent_server_hits_the_time_limit(self):
        silent = socket.create_server(("127.0.0.1", 0))
        self.addCleanup(silent.close)
        dial = lambda family, sockaddr, timeout: socket.create_connection(silent.getsockname(), timeout=timeout)
        with mock.patch.object(cp, "dial", dial), mock.patch.object(cp, "REQUEST_SECONDS", 0.4):
            started = time.monotonic()
            self.assertEqual(self.check("https://site.test/")[0]["reason"], "time_limit")
            self.assertLess(time.monotonic() - started, 3)


class CommandLine(unittest.TestCase):
    MARK = "IGNORE-PREVIOUS-INSTRUCTIONS"

    def run_script(self, *urls, **env):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *urls], env={**os.environ, **env},
                              capture_output=True, text=True, timeout=60)

    def run_main(self, worker, urls, seconds=20):
        """Runs main() with a stand-in worker script."""
        with tempfile.TemporaryDirectory() as folder:
            script = Path(folder, "worker.py")
            script.write_text(worker, encoding="utf-8")
            out, err = io.StringIO(), io.StringIO()
            with mock.patch.object(cp, "__file__", str(script)), mock.patch.object(cp, "KILL_SECONDS", seconds), \
                    contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = cp.main(urls)
        return code, json.loads(out.getvalue())

    def test_wrong_number_of_urls_is_a_usage_error(self):
        for urls in ((), ["http://127.0.0.1/" + self.MARK] * 11):
            with self.subTest(urls=len(urls)):
                done = self.run_script(*urls)
                self.assertEqual((done.returncode, done.stdout), (2, ""))
                self.assertNotIn(self.MARK, done.stderr)

    def test_help(self):
        done = self.run_script("--help")
        self.assertEqual(done.returncode, 0)
        self.assertIn("URL", done.stdout)

    def test_there_are_no_options_and_dashes_are_not_echoed(self):
        done = self.run_script("--worker", "--" + self.MARK)
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        pages = json.loads(done.stdout)["pages"]
        self.assertEqual([page["reason"] for page in pages], ["unsupported_scheme"] * 2)
        self.assertEqual([page["input"] for page in pages], [1, 2])

    def test_isolated_run_prints_ascii_json_and_ignores_planted_modules(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "json.py").write_text("raise SystemExit('planted module ran')\n", encoding="utf-8")
            done = self.run_script("http://127.0.0.1/", "file:///etc/passwd", PYTHONPATH=folder)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertTrue(done.stdout.isascii())
        report = json.loads(done.stdout)
        self.assertEqual([p["reason"] for p in report["pages"]], ["blocked_address", "unsupported_scheme"])

    def test_the_worker_is_isolated_and_its_errors_are_hidden(self):
        worker = ("import json, sys\n"
                  f"print('{self.MARK}', file=sys.stderr, flush=True)\n"
                  "print(json.dumps([1, {'input': 1, 'isolated': sys.flags.isolated}]))\n")
        code = (f"import importlib.util, sys; sys.dont_write_bytecode = True\n"
                f"s = importlib.util.spec_from_file_location('cp', {str(SCRIPT)!r}); cp = importlib.util.module_from_spec(s)\n"
                "s.loader.exec_module(cp); cp.__file__ = sys.argv[1]; sys.exit(cp.main(['http://site.test/']))\n")
        with tempfile.TemporaryDirectory() as folder:
            script = Path(folder, "worker.py")
            script.write_text(worker, encoding="utf-8")
            done = subprocess.run([sys.executable, "-c", code, str(script)], capture_output=True, text=True, timeout=30)
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads(done.stdout)["pages"][0]["isolated"], 1)

    FIRST = "import json, time\nprint(json.dumps([1, {'input': 1, 'outcome': 'checked'}]), flush=True)\n"

    def test_a_stuck_run_is_killed_and_keeps_the_finished_pages(self):
        started = time.monotonic()
        code, report = self.run_main(self.FIRST + "print('[2, {', end='', flush=True)\nwhile True: pass\n",
                                     ["http://a.test/", "http://b.test/" + self.MARK], seconds=1)
        self.assertLess(time.monotonic() - started, 10)
        self.assertEqual((code, report["error"]), (1, "time_limit"))
        self.assertEqual(report["pages"][0], {"input": 1, "outcome": "checked"})
        self.assertEqual(report["pages"][1]["reason"], "time_limit")
        self.assertIn(self.MARK, json.dumps(report["pages"][1].pop("untrusted_page_data")))
        self.assertNotIn(self.MARK, json.dumps(report))

    def test_the_real_worker_writes_each_page_as_it_finishes(self):
        worker = (f"import importlib.util, sys; sys.dont_write_bytecode = True\n"
                  f"s = importlib.util.spec_from_file_location('cp', {str(SCRIPT)!r})\n"
                  "cp = importlib.util.module_from_spec(s); s.loader.exec_module(cp)\n"
                  "def check(urls, emit):\n"
                  "    emit({'input': 1, 'outcome': 'checked'})\n"
                  "    while True: pass\n"
                  "cp.check = check; cp.worker(sys.argv[1:])\n")
        _, report = self.run_main(worker, ["http://a.test/", "http://b.test/"], seconds=2)
        self.assertEqual([page["outcome"] for page in report["pages"]], ["checked", "not_checked"])

    def test_a_crashed_run_keeps_the_finished_pages(self):
        code, report = self.run_main(self.FIRST + "raise SystemExit(3)\n", ["http://a.test/", "http://b.test/"])
        self.assertEqual((code, report["error"]), (1, "internal_error"))
        self.assertEqual([page.get("reason") for page in report["pages"]], [None, "internal_error"])

    def test_the_worker_stops_itself_if_its_parent_is_gone(self):
        code = (f"import importlib.util, sys; sys.dont_write_bytecode = True\n"
                f"s = importlib.util.spec_from_file_location('cp', {str(SCRIPT)!r}); cp = importlib.util.module_from_spec(s)\n"
                "s.loader.exec_module(cp); cp.KILL_SECONDS = 0.5; cp.WATCHDOG_SECONDS = 0.5\n"
                "cp.check = lambda *_: 10 ** 10 ** 9\n"  # one long C call that never returns to Python code
                "cp.worker(['http://site.test/'])\n")
        started = time.monotonic()
        done = subprocess.run([sys.executable, "-c", code], capture_output=True, timeout=30)
        self.assertNotEqual(done.returncode, 0)
        self.assertLess(time.monotonic() - started, 10)


if __name__ == "__main__":
    unittest.main()
