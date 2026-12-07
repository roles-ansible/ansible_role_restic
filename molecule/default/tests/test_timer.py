TIMER = "restic-test_ci.timer"
SERVICE = "restic-test_ci.service"


def test_timer_is_enabled(host):
    cmd = host.run(f"systemctl is-enabled {TIMER}")
    assert cmd.rc == 0
    assert cmd.stdout.strip() == "enabled"


def test_timer_is_active(host):
    cmd = host.run(f"systemctl is-active {TIMER}")
    assert cmd.rc == 0
    assert cmd.stdout.strip() == "active"


def test_timer_has_next_elapse(host):
    cmd = host.run(f"systemctl show {TIMER} -p NextElapseUSecRealtime --value")
    assert cmd.rc == 0
    value = cmd.stdout.strip()
    assert value
    assert value != "n/a"


def test_service_not_in_failed_state(host):
    cmd = host.run(f"systemctl is-failed {SERVICE}")
    assert cmd.stdout.strip() != "failed"
