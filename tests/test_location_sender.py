from one_chat.location_sender import LocationSender


def test_send_location_success(requests_mock):
    ls = LocationSender("dummy")
    expected = {"status": "success"}
    req = requests_mock.post(ls.url, json=expected, status_code=200)
    resp = ls.send_location("U1", "B1", 13.7563, 100.5018, "Bangkok")
    assert resp == expected
    body = req.last_request.json()
    assert body["latitude"] == 13.7563
    assert body["longitude"] == 100.5018
    assert "custom_notification" not in body


def test_send_location_error(requests_mock):
    ls = LocationSender("dummy")
    expected = {"status": "fail", "message": "bad"}
    requests_mock.post(ls.url, json=expected, status_code=400)
    resp = ls.send_location("U1", "B1", "13.7", "100.5", "Bangkok")
    assert resp["status"] == "fail"
