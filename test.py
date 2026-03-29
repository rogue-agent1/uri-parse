from uri_parse import parse_uri, build_uri, url_encode, url_decode
u = parse_uri("https://example.com:8080/path?q=hello&n=1#top")
assert u["scheme"] == "https"
assert u["host"] == "example.com"
assert u["port"] == 8080
assert u["path"] == "/path"
assert u["params"]["q"] == "hello"
assert u["fragment"] == "top"
u2 = parse_uri("http://user@host/p")
assert u2["userinfo"] == "user"
built = build_uri(scheme="https", host="x.com", path="/api", params={"q":"test"})
assert "https://x.com/api?q=test" == built
assert url_encode("hello world") == "hello%20world"
assert url_decode("hello%20world") == "hello world"
print("uri_parse tests passed")
