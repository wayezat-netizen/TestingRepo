from app import app, count_items

c = app.test_client()


def test_search():
    assert c.get("/search?name=pen").json["items"] == [["pen", 10]]


def test_echo():
    assert c.get("/echo?text=hi").text.strip() == "hi"


def test_file():
    assert "Welcome" in c.get("/file?name=readme.txt").text


def test_calc():
    assert c.get("/calc?expr=2%2B3").text == "5"


def test_hello():
    assert "Ali" in c.get("/hello?name=Ali").text


def test_admin_rejects_wrong_password():
    assert c.post("/admin", data={"password": "no"}).status_code == 403


def test_hash():
    assert c.post("/hash", data={"password": "a"}).status_code == 200


def test_count():
    assert count_items("pen") == 1
