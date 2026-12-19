from app import archive


def test_average_includes_every_observation():
    window = archive.RecentWindow()

    assert window.observe(3) is None
    assert window.observe(6) is None
    assert window.observe(9) == 6.0


def test_rotation_does_not_divide_by_zero(monkeypatch):
    clock = [0.0]
    monkeypatch.setattr(archive.time, "monotonic", lambda: clock[0])

    window = archive.RecentWindow()

    assert window.observe(3) is None
    assert window.observe(6) is None

    clock[0] = 91.0

    assert window.observe(9) == 9.0


def test_multiple_window_rotations(monkeypatch):
    clock = [0.0]
    monkeypatch.setattr(archive.time, "monotonic", lambda: clock[0])

    window = archive.RecentWindow()

    for timestamp in (0.0, 91.0, 182.0):
        clock[0] = timestamp

        assert window.observe(3) is None
        assert window.observe(6) is None
        assert window.observe(9) == 6.0
